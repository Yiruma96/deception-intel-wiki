---
title: "[样本] ClickFix实采3228样本-呈现形态与隐藏注入分布（独立页vs覆盖层vs代码内嵌）"
schema_version: "2.3"
entry_type: "样本"
platform: "Windows/macOS"
category: "[ClickFix命令诱导] ClickFix Inducement"
sample_scope: "ClickFix 实采 3,228 条黑样本"
share_summary: "独立诱骗页 64.7%｜被黑站点覆盖层 16.2%｜代码内嵌 10.3%"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "Windows/macOS"
  - "比例基线"
---

# [样本] ClickFix实采3228样本-呈现形态与隐藏注入分布（独立页vs覆盖层vs代码内嵌）

## 1. ClickFix 3,228 样本呈现形态（`presentation`）精确分布
在闭环评测与误报治理中，明确 ClickFix 的页面呈现形态对决定“何时触发视觉 OCR / DOM 解析”至关重要：

| 页面呈现形态（`presentation`） | 实采样本数 | 占 3,228 总库比例 | 端侧检测关注点 |
| :--- | ---: | ---: | :--- |
| **`standalone_lure`**（独立钓鱼诱骗页） | 2,087 | **64.7%** | 独立落地页，直接命中域名信誉 + 剪贴板写入 + 诱骗话术 |
| **`injected_overlay`**（被入侵合法站点注入覆盖层） | 523 | **16.2%** | **高隐蔽绕过**：宿主页域名本身合法，不能仅靠域名白名单放行 |
| **`code_embedded`**（嵌入代码/脚本或隐蔽逻辑） | 331 | **10.3%** | 需结合脚本行为与剪贴板 API 调用捕获 |
| **`no_visible_lure`**（无可见页面诱骗/已失效或纯载荷） | 287 | **8.9%** | 仅靠纯视觉截屏会漏检，需静态脚本/终端执行链兜底 |

## 2. 对端侧检测架构（SG + 3B Agent）的直接启示
1. **`injected_overlay` 占 16.2%（523 条）**：说明超过六分之一的 ClickFix 活跃在被攻陷的正常网站之上，域名黑白名单必然漏报，必须在渲染层检测覆盖弹窗与剪贴板写入事件。
2. **多语种与对抗噪声**：全库包含 `multilingual_i18n`（77/3228 (2.4%)）、`ocr_noise`（396/3228 (12.3%)）及 `homoglyph_or_zero_width` 同形/零宽字符对抗（29/3228 (0.9%)），要求 3B Agent 具备跨语种语义泛化与 Unicode 清洗能力。

## 3. 关联 `[事件]` 与本地一手数据源
- [[[APT] 朝鲜BlueNoroff假冒Zoom深度伪造音频故障与ClickFix入侵Web3案]]
- [[[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击]]
- [[[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击]]
- [[[事件] ClickFix 假Google Meet与Zoom麦克风音频故障修复命令窃密]]
- [[[事件] ErrTraffic与ClearFake链上合约跨系统自适应ClickFix分发框架]]
- [[[事件] Latrodectus接班IcedID假版权投诉与WebDAV_MSI及ClickFix加载器]]
- 本地一手数据源：`clickfix-detector/docs/黑样本诱导话术分类/分类结果.csv`

## 5. 3,228 实采库语种与来源分布补充（跨端泛化依据）

### 5.1 诱骗语种 Top 10 占比
| 语种（`lure_lang`） | 样本数 | 占 3,228 总库比例 |
| :--- | ---: | ---: |
| `en` | 2,081 | 64.5% |
| `unknown` | 395 | 12.2% |
| `zh` | 261 | 8.1% |
| `multi` | 67 | 2.1% |
| `fr` | 66 | 2.0% |
| `ja` | 64 | 2.0% |
| `ru` | 63 | 2.0% |
| `cs` | 62 | 1.9% |
| `it` | 46 | 1.4% |
| `de` | 46 | 1.4% |

### 5.2 实采数据来源分布
| 采集来源（`cohort`） | 样本数 | 占 3,228 总库比例 |
| :--- | ---: | ---: |
| `自构多语种诱导扩充` | 1,193 | 37.0% |
| `ClickFix Hunter` | 973 | 30.1% |
| `自构失陷长网页挂马` | 435 | 13.5% |
| `自构FileFix与DownloadFix扩充` | 204 | 6.3% |
| `CTI战报实页复刻` | 150 | 4.6% |
| `自构（基于CTI战报复现）` | 132 | 4.1% |
| `自构对抗` | 32 | 1.0% |
| `自构多语种边界对抗` | 32 | 1.0% |
