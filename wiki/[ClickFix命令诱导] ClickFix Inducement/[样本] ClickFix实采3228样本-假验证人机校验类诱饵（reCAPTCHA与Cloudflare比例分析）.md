---
title: "[样本] ClickFix实采3228样本-假验证人机校验类诱饵（reCAPTCHA与Cloudflare比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "Windows/macOS"
category: "[ClickFix命令诱导] ClickFix Inducement"
sample_scope: "ClickFix 实采 3,228 条黑样本"
share_summary: "假人机验证合计 1,308/3,228 (40.5%)：reCAPTCHA 26.5% + Cloudflare 12.5%"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "Windows/macOS"
  - "比例基线"
---

# [样本] ClickFix实采3228样本-假验证人机校验类诱饵（reCAPTCHA与Cloudflare比例分析）

## 1. 类别定位与 3,228 实采样本比例基线
本类聚合 ClickFix 实采黑样本库（总计 **3,228 条**）中以**假冒人机验证（Fake CAPTCHA）**为核心借口的三大子类，合计 **`1,308/3,228`（40.5%）**：

| 诱饵子类（`pretext`） | 实采样本数 | 占 3,228 总库比例 | 典型伪装品牌/界面 |
| :--- | ---: | ---: | :--- |
| **`fake_recaptcha`** | 854 | **26.5%** | 仿冒 Google reCAPTCHA 勾选框 + 展开 3 步粘贴命令 |
| **`fake_cloudflare`** | 402 | **12.5%** | 仿冒 Cloudflare Turnstile / “验证您是真人” |
| **`generic_human_check`** | 52 | **1.6%** | 通用人机核验 / 反机器人验证弹窗 |
| **人机验证大类合计** | **1,308** | **40.5%** | — |

## 2. 话术战术标签触发比例（基于 1,308 条实采样本）
- **分步操作指令（`tactic_step_by_step`）**：`1010/1308 (77.2%)`
- **伪造验证码/核验码（`tactic_verification_code`）**：`566/1308 (43.3%)`
- **品牌仿冒（`tactic_brand`）**：`1105/1308 (84.5%)`
- **安抚降防话术（`tactic_reassurance`）**：`207/1308 (15.8%)`
- **利益诱惑或访问阻断（`tactic_benefit_or_block`）**：`376/1308 (28.7%)`

## 3. 3B Agent 端侧判定要点
假人机验证占 ClickFix 明确可见诱饵的最大比例（40.5%）。端侧核心判据极其清晰：**任何真实 CAPTCHA 绝不会将命令行写入剪贴板并要求用户按下 `Win+R` / 打开终端粘贴回车**。结合“浏览器剪贴板写入高危命令 + 页面出现人机验证与分步快捷键图示”即可实现高召回、极低误报拦截。

## 4. 关联 `[事件]` 与本地一手数据源
- [【APT】 朝鲜BlueNoroff假冒Zoom深度伪造音频故障与ClickFix入侵Web3案](./%5BAPT%5D%20%E6%9C%9D%E9%B2%9CBlueNoroff%E5%81%87%E5%86%92Zoom%E6%B7%B1%E5%BA%A6%E4%BC%AA%E9%80%A0%E9%9F%B3%E9%A2%91%E6%95%85%E9%9A%9C%E4%B8%8EClickFix%E5%85%A5%E4%BE%B5Web3%E6%A1%88.md)
- [【事件】 ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击](./%5B%E4%BA%8B%E4%BB%B6%5D%20ClearFake%20%E6%BB%A5%E7%94%A8BSC%E6%99%BA%E8%83%BD%E5%90%88%E7%BA%A6%E6%89%98%E7%AE%A1%E5%8A%A0%E5%AF%86%E5%81%87Turnstile%E4%B8%8EClickFix%E6%94%BB%E5%87%BB.md)
- [【事件】 ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击](./%5B%E4%BA%8B%E4%BB%B6%5D%20ClickFix%20%E5%81%87Booking.com%E9%85%92%E5%BA%97%E5%AE%A2%E6%9C%8D%E8%AE%A2%E5%8D%95%E5%BC%82%E5%B8%B8%E4%B8%8E%E4%BD%8F%E5%AE%A2%E4%BA%8C%E6%AC%A1%E7%9B%97%E5%88%B7%E6%94%BB%E5%87%BB.md)
- [【事件】 ClickFix 假Google Meet与Zoom麦克风音频故障修复命令窃密](./%5B%E4%BA%8B%E4%BB%B6%5D%20ClickFix%20%E5%81%87Google%20Meet%E4%B8%8EZoom%E9%BA%A6%E5%85%8B%E9%A3%8E%E9%9F%B3%E9%A2%91%E6%95%85%E9%9A%9C%E4%BF%AE%E5%A4%8D%E5%91%BD%E4%BB%A4%E7%AA%83%E5%AF%86.md)
- [【事件】 ErrTraffic与ClearFake链上合约跨系统自适应ClickFix分发框架](./%5B%E4%BA%8B%E4%BB%B6%5D%20ErrTraffic%E4%B8%8EClearFake%E9%93%BE%E4%B8%8A%E5%90%88%E7%BA%A6%E8%B7%A8%E7%B3%BB%E7%BB%9F%E8%87%AA%E9%80%82%E5%BA%94ClickFix%E5%88%86%E5%8F%91%E6%A1%86%E6%9E%B6.md)
- [【事件】 Latrodectus接班IcedID假版权投诉与WebDAV_MSI及ClickFix加载器](./%5B%E4%BA%8B%E4%BB%B6%5D%20Latrodectus%E6%8E%A5%E7%8F%ADIcedID%E5%81%87%E7%89%88%E6%9D%83%E6%8A%95%E8%AF%89%E4%B8%8EWebDAV_MSI%E5%8F%8AClickFix%E5%8A%A0%E8%BD%BD%E5%99%A8.md)
- 本地一手数据源：`clickfix-detector/docs/黑样本诱导话术分类/分类结果.csv`（3,228 条）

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
