#!/usr/bin/env python3
"""
钱包追踪系统 - 后端API
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime, timezone
import requests
import pandas as pd
import os
import re

app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)

# 配置
INFO_URL = "https://api.hyperliquid.xyz/info"
INITIAL_EQUITY = 10_000.0
SESSION = requests.Session()
SESSION.headers.update({"Content-Type": "application/json"})

# 简单的手机号验证存储（生产环境应该用数据库）
VERIFIED_PHONES = {}

def call_info(payload: dict):
    """调用Hyperliquid API"""
    resp = SESSION.post(INFO_URL, json=payload, timeout=20)
    resp.raise_for_status()
    return resp.json()

def verify_phone(phone: str) -> bool:
    """验证手机号格式"""
    # 简单的手机号验证（支持中国大陆手机号）
    pattern = r'^1[3-9]\d{9}$'
    return bool(re.match(pattern, phone))

@app.route('/')
def index():
    """首页"""
    return send_from_directory('static', 'index.html')

@app.route('/api/verify-phone', methods=['POST'])
def verify_phone_number():
    """手机号验证"""
    data = request.json
    phone = data.get('phone', '')
    
    if not verify_phone(phone):
        return jsonify({'success': False, 'message': '手机号格式不正确'}), 400
    
    # 简单的验证逻辑（实际应该发送验证码）
    # 这里为了演示，直接标记为已验证
    VERIFIED_PHONES[phone] = True
    
    return jsonify({
        'success': True,
        'message': '验证成功',
        'verified': True
    })

@app.route('/api/trades', methods=['POST'])
def get_trades():
    """获取交易记录"""
    data = request.json
    address = data.get('address', '').strip()
    phone = data.get('phone', '')
    
    # 检查手机号是否已验证
    if phone not in VERIFIED_PHONES:
        return jsonify({'success': False, 'message': '请先验证手机号'}), 401
    
    if not address:
        return jsonify({'success': False, 'message': '请输入钱包地址'}), 400
    
    try:
        # 获取交易数据
        trades_data = call_info({"type": "userFills", "user": address})
        fills = trades_data if isinstance(trades_data, list) else trades_data.get("fills", [])
        
        if not fills:
            return jsonify({
                'success': True,
                'trades': [],
                'positions': [],
                'chart_data': [],
                'total_equity': INITIAL_EQUITY
            })
        
        # 处理交易数据
        rows = []
        for f in fills:
            ts_ms = f.get("time") or f.get("timestamp")
            rows.append({
                "time": datetime.fromtimestamp(ts_ms / 1000, tz=timezone.utc) if ts_ms else None,
                "timestamp": ts_ms,
                "symbol": f["coin"],
                "side": "Buy" if f["side"] == "B" else "Sell",
                "price": float(f["px"]),
                "size": float(f["sz"]),
                "fee": float(f.get("fee", 0.0)),
            })
        
        df = pd.DataFrame(rows).sort_values("time").reset_index(drop=True)
        
        # 计算盈亏
        pnl_df = compute_realized_pnl(df, address)
        
        # 获取当前持仓
        positions = get_current_positions(address)
        
        # 准备返回数据
        trades = []
        for _, row in df.iterrows():
            trades.append({
                'timestamp': row['timestamp'],
                'time': row['time'].isoformat() if row['time'] else None,
                'symbol': row['symbol'],
                'side': row['side'],
                'price': row['price'],
                'size': row['size'],
                'fee': row['fee']
            })
        
        # 图表数据
        chart_data = []
        if not pnl_df.empty:
            for _, row in pnl_df.iterrows():
                chart_data.append({
                    'time': row['time'].isoformat() if row['time'] else None,
                    'net_value': row.get('net_value', INITIAL_EQUITY),
                    'realized_pnl': row.get('realized_cum', 0)
                })
        
        # 计算总权益
        total_equity = INITIAL_EQUITY
        if not pnl_df.empty and 'realized_cum' in pnl_df.columns:
            total_equity = INITIAL_EQUITY + pnl_df['realized_cum'].iloc[-1]
        
        # 加上未实现盈亏
        if not positions.empty:
            for _, pos in positions.iterrows():
                if pos.get('unrealized_pnl'):
                    total_equity += pos['unrealized_pnl']
        
        return jsonify({
            'success': True,
            'trades': trades[::-1],  # 倒序，最新的在前
            'positions': positions.to_dict('records'),
            'chart_data': chart_data,
            'total_equity': total_equity,
            'realized_pnl': pnl_df['realized_cum'].iloc[-1] if not pnl_df.empty else 0
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'获取数据失败: {str(e)}'
        }), 500

def compute_realized_pnl(df: pd.DataFrame, address: str) -> pd.DataFrame:
    """计算已实现盈亏"""
    if df.empty:
        return pd.DataFrame()
    
    results = []
    for symbol, g in df.groupby("symbol", sort=False):
        g = g.sort_values("time")
        pos = 0.0
        avg_cost = 0.0
        realized = 0.0
        rows = []
        
        for _, r in g.iterrows():
            side_mult = 1.0 if r["side"] == "Buy" else -1.0
            trade_sz = side_mult * r["size"]
            trade_px = r["price"]
            fee = r["fee"]
            
            if pos == 0 or (pos > 0 and trade_sz > 0) or (pos < 0 and trade_sz < 0):
                new_pos = pos + trade_sz
                if new_pos == 0:
                    avg_cost = 0.0
                else:
                    avg_cost = (abs(pos) * avg_cost + abs(trade_sz) * trade_px) / abs(new_pos)
                pos = new_pos
                realized_step = 0.0
            else:
                reduce_sz = min(abs(pos), abs(trade_sz))
                realized_step = (trade_px - avg_cost) * (reduce_sz if pos > 0 else -reduce_sz)
                realized += realized_step
                pos += trade_sz
                if pos == 0:
                    avg_cost = 0.0
            
            net_fee = -abs(fee)
            rows.append({
                "time": r["time"],
                "symbol": symbol,
                "side": r["side"],
                "price": trade_px,
                "size": r["size"],
                "fee": fee,
                "position_after": pos,
                "avg_cost_after": avg_cost,
                "realized_step": realized_step + net_fee,
                "realized_cum": realized + net_fee,
            })
            realized += net_fee
        
        results.append(pd.DataFrame(rows))
    
    out = pd.concat(results).sort_values("time").reset_index(drop=True) if results else pd.DataFrame()
    if not out.empty:
        out["net_value"] = INITIAL_EQUITY + out["realized_cum"]
    return out

def get_current_positions(address: str) -> pd.DataFrame:
    """获取当前持仓"""
    try:
        data = call_info({"type": "userState", "user": address})
        positions = []
        
        for ap in data.get("assetPositions", []):
            pos = ap.get("position", {})
            if pos and float(pos.get("szi", 0)) != 0:
                positions.append({
                    "symbol": ap["coin"],
                    "size": float(pos["szi"]),
                    "entry_price": float(pos.get("entryPx", 0.0)),
                    "leverage": float(pos.get("leverage", 0.0)),
                })
        
        df = pd.DataFrame(positions)
        
        # 计算未实现盈亏
        if not df.empty:
            try:
                mids = call_info({"type": "allMids"})
                unreal_pnl = []
                
                for _, r in df.iterrows():
                    sym = r["symbol"]
                    mid = float(mids.get(sym, 0))
                    entry = r["entry_price"]
                    size = r["size"]
                    unreal = (mid - entry) * size if mid > 0 else 0
                    unreal_pnl.append(unreal)
                
                df['current_price'] = [float(mids.get(sym, 0)) for sym in df['symbol']]
                df['unrealized_pnl'] = unreal_pnl
            except:
                df['current_price'] = 0
                df['unrealized_pnl'] = 0
        
        return df
        
    except Exception as e:
        print(f"Error getting positions: {e}")
        return pd.DataFrame()

if __name__ == '__main__':
    # 确保static目录存在
    os.makedirs('static', exist_ok=True)
    
    # 生产环境配置
    import os
    port = int(os.environ.get('PORT', 8080))
    debug = os.environ.get('DEBUG', 'false').lower() == 'true'
    
    app.run(host='0.0.0.0', port=port, debug=debug)

