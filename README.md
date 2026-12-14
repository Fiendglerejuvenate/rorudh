> 🚀 **free trading signals — daily picks** — [start here](https://194-242-56-10.sslip.io/m/gh)

# A-Share Smart Stock Selection System V2.0

[![CI](https://github.com/xiaopengm3-ai/stock-picker/actions/workflows/ci.yml/badge.svg)](https://github.com/xiaopengm3-ai/stock-picker/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)](https://www.python.org/)

An institutional-grade quantitative research framework — built for individual investors.

Across the entire market of 4000+ A-share stocks, a seven-dimensional composite score — **fundamentals × technicals × capital flows × industry × news × catalysts × market regime** — is used to hand-pick the 1–2 highest-quality targets daily.

## Core Features

- **41 factors**: valuation / growth / quality / expectations + trend / momentum / volume-price / patterns / multi-timeframe + northbound / institutional / chip concentration + industry strength + news sentiment + catalysts
- **Quantitative rigor**: look-ahead bias prevention, survivorship-bias handling, industry neutralization, market-cap neutralization, MAD outlier removal, ZScore standardization
- **AI-enhanced**: pluggable multi-model support for OpenAI / Claude / Gemini / DeepSeek / Local, with news sentiment analysis, catalyst identification, and investment-thesis generation
- **Market-adaptive**: bull/bear detection across four major indices, with dynamic factor-weight adjustment
- **Full closed loop**: selection → holding → exit (time / technical / fundamental take-profit and stop-loss + tiered position reduction)
- **YAML-driven configuration**: change weights / thresholds without touching code
- **Built-in backtesting**: daily loop + T+1 execution simulation + performance metrics + grid-search optimization
- **Factor evaluation**: IC / ICIR analysis + layered backtesting + contribution rate + automatic down-weighting and elimination

## Quick Start

```bash
# 安装依赖
pip install -r requirements.txt

# 运行选股（默认 Top 2）
python main.py

# 详细输出
python main.py --verbose --top 5

# 指定历史日期
python main.py --date 2026-01-15

# 回测
python main.py --backtest --start 2024-01-01 --end 2025-12-31

# 权重优化
python main.py --optimize

# AI 分析（需要 API key）
python main.py --ai openai
```

> All of the above commands are run from inside the `stock-picker/` directory.

### Packaging as a Standalone EXE

```bash
pip install pyinstaller
pyinstaller --onefile --name StockPicker --add-data "config.yaml;." main.py
# exe 在 dist/StockPicker.exe
```

Place `config.yaml` in the same directory as the exe, then double-click to run.

## Configuration

All parameters are adjusted in `config.yaml`:

```yaml
weights:
  fundamental: 0.35    # 基本面权重
  technical: 0.25      # 技术面权重
  capital_flow: 0.10   # 资金行为权重
  industry: 0.10       # 行业景气权重
  news: 0.10           # 消息面权重
  catalyst: 0.05       # 催化剂权重
  market_regime: 0.05  # 市场环境权重

screening:
  top_n: 2             # 每日输出数量
  min_score: 60        # 最低分数阈值

ai:
  provider: "none"     # openai/claude/gemini/deepseek/local/none
  model: "gpt-4o-mini"
```

## Example Output

```text
══════════════════════════════════════════════════════════════
  A股智能选股系统 V2.0  选股日期: 2026-06-02
══════════════════════════════════════════════════════════════

  ── 市场环境 ───────────────────────────────────────
  温度: 58/100  震荡偏多  建议仓位: 60%
  上证指数: 3245.18 多头  沪深300: 3891.42 多头

╔══════════════════════════════════════════════════════════╗
║  🏆 #1  贵州茅台 (600519)
║      推荐等级: S  ⭐⭐⭐⭐⭐  周期: 中线
║      最终得分: 87.3 / 100
║      行业: 食品饮料
╠══════════════════════════════════════════════════════════╣
║  评分明细:
║    基本面: 52.2    技术面: 22.1    资金面: 8.5
║    行业面: 7.2     消息面: 7.8     催化剂: 4.3
║    市场环境: 4.1
╠──────────────────────────────────────────────────────╣
║  投资逻辑 (AI): 贵州茅台作为高端白酒龙头，当前PE处于...
║  风险提示: ⚡ 白酒消费税改革 ⚡ 消费复苏不及预期
╚══════════════════════════════════════════════════════════╝
```

## Architecture

```text
stock-picker/
├── main.py              CLI 入口，8 步流水线
├── config.yaml          全局 YAML 配置
│
├── data/                数据采集与治理 (akshare + 缓存 + 质量检查)
├── preprocessing/       因子预处理 (MAD/ZScore/行业市值中性化/防未来函数)
│
├── factors/             因子引擎 (41 因子 F01–F41)
│   ├── fundamental/     基本面：估值 + 成长 + 质量 + 预期
│   ├── technical/       技术面：趋势 + 动量 + 量价 + 形态 + 多周期
│   ├── capital/         资金面：北向 + 主力 + 筹码
│   ├── industry/        行业面：景气度 + 相对强度
│   ├── news/            消息面：资讯情绪 + 社区情绪
│   └── catalyst/        催化剂：预增/回购/增持/并购/政策
│
├── ai/                  大模型 AI 分析层 (5 模型可插拔)
├── environment/         市场状态识别 (四大指数牛熊 + 权重自适应)
├── exit/                卖出逻辑 (时间/技术/基本面/分级止盈止损)
├── risk/                风险控制 (硬过滤/流动性/行业集中度/黑名单)
├── eval/                因子评价 (IC/ICIR/分层回测/贡献率/自动降权)
├── backtest/            回测引擎 (逐日循环/T+1 模拟/绩效/优化)
├── scoring/             评分融合 (7 维加权 100%)
└── output/              CLI 输出 (打分卡 + AI 投资逻辑)
```

## 技术栈

| 类别 | 选型 |
|---|---|
| 语言 | Python 3.10+ |
| 数据 | akshare + 东方财富爬虫 |
| 处理 | pandas, numpy, scikit-learn |
| 缓存 | pyarrow (Parquet) |
| AI | openai, anthropic, ollama |
| 测试 | pytest |
| 打包 | PyInstaller |

## 开发

仓库根目录的 `tests/` 是轻量冒烟测试（配置完整性、权重归一），`stock-picker/tests/` 是因子与评分逻辑的单元测试。

```bash
# 安装测试依赖（不需要 PyQt6）
pip install pandas numpy pyyaml scikit-learn pytest

# 全部测试
PYTHONPATH=stock-picker pytest -q

# 只跑冒烟测试
pytest tests/ -q
```

CI 在 Python 3.10 / 3.11 / 3.12 上跑语法编译 + ruff + pytest，见 `.github/workflows/ci.yml`。

## 开发计划

| 阶段 | 内容 | 状态 |
|---|---|---|
| Phase 1 | 基础设施 + 因子引擎 (F01–F38) | ✅ |
| Phase 2 | AI + 消息 + 催化剂 + 市场环境 + 卖出 | ✅ |
| Phase 3 | 回测 + 因子评价 + 风控 + 优化 | ✅ |

## 免责声明

本系统仅提供研究参考，**不构成任何投资建议**。股市有风险，投资需谨慎。

- 历史回测表现不代表未来收益，样本内结果存在过拟合风险
- 数据来自公开接口，可能存在延迟、缺失或错误
- 使用本项目进行实盘交易的全部风险由使用者自行承担

作者不对任何直接或间接的投资损失负责。请在使用前自行评估风险，并遵守所在地区的法律法规。

## License

[MIT](LICENSE) © 2026 xectro


---

**📡 free trading signals — daily picks** → https://194-242-56-10.sslip.io/m/gh
