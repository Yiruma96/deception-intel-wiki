---
title: "[样本] ClickFix实采3228样本-假报错修复与文档解锁类诱饵（比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "Windows/macOS"
category: "[ClickFix命令诱导] ClickFix Inducement"
sample_scope: "ClickFix 实采 3,228 条黑样本"
share_summary: "error_fix 3.4% + doc_unlock 3.4%；引导路径 win_run 35.5% / mac_terminal 6.4%"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "Windows/macOS"
  - "比例基线"
---

# [样本] ClickFix实采3228样本-假报错修复与文档解锁类诱饵（比例分析）

## 1. 类别定位与 3,228 实采样本比例基线
除假人机验证外，ClickFix 实采库中另一类高威胁、高转化场景是**假报错修复（`error_fix`）与文档/SSO 解锁（`doc_unlock` / `enterprise_sso`）**，常嵌入企业办公、软件故障排查或加密文档查看流程中，合计 **`235/3,228`（7.3%）**（另有其他定制诱饵 `other_lure` 占 `1,398/3,228` = 43.3%）：

| 诱饵子类（`pretext`） | 实采样本数 | 占 3,228 总库比例 | 典型伪装场景 |
| :--- | ---: | ---: | :--- |
| **`error_fix`** | 109 | **3.4%** | 浏览器报错、音频/字体缺失、Windows Update 故障修复 |
| **`doc_unlock`** | 109 | **3.4%** | 加密 PDF/Word/共享文档解码解锁、Teams/Zoom 会议修复 |
| **`enterprise_sso`** | 8 | **0.2%** | 企业单点登录认证修复 |
| **`implicit_gateway`** | 8 | **0.2%** | 隐蔽网关校验跳转 |
| **`other_lure`（长尾定制）** | 1,398 | **43.3%** | 加密空投、招聘面试、盗版软件、AI 工具激活等长尾借口 |

## 2. 全库端侧命令引导路径（`guide_path`）精确比例
| 端侧命令执行引导路径 | 样本数 | 占 3,228 总库比例 | 目标系统 |
| :--- | ---: | ---: | :--- |
| **`win_run`**（`Win+R` 运行框） | 1,147 | **35.5%** | Windows |
| **`generic_terminal`**（通用终端/命令行） | 760 | **23.5%** | 跨平台 |
| **`none`**（无显式快捷键引导/纯代码或隐蔽页） | 579 | **17.9%** | 混合 |
| **`win_x_terminal`**（`Win+X` 快捷终端/PowerShell） | 506 | **15.7%** | Windows |
| **`mac_terminal`**（macOS Terminal 粘贴执行） | 205 | **6.4%** | macOS |
| **`win_mixed` + `cross_platform`** | 31 | **1.0%** | Windows / 跨平台 |

## 3. 3B Agent 端侧判定要点
`error_fix` 与 `doc_unlock` 在企业终端上的欺骗性显著高于通用验证码（贴合办公语境），且 **`mac_terminal` 已占 6.4%（205 条）**，证明 ClickFix 已明显向 macOS/桌面端跨平台外溢。检测模型必须同时覆盖 `Win+R`、`Win+X`、以及 macOS Terminal `curl | sh` 粘贴执行链路。

## 4. 关联 `[事件]` / `[APT]` 与本地一手数据源
- [【APT】 朝鲜BlueNoroff假冒Zoom深度伪造音频故障与ClickFix入侵Web3案](./%5BAPT%5D%20%E6%9C%9D%E9%B2%9CBlueNoroff%E5%81%87%E5%86%92Zoom%E6%B7%B1%E5%BA%A6%E4%BC%AA%E9%80%A0%E9%9F%B3%E9%A2%91%E6%95%85%E9%9A%9C%E4%B8%8EClickFix%E5%85%A5%E4%BE%B5Web3%E6%A1%88.md)
- [【事件】 ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击](./%5B%E4%BA%8B%E4%BB%B6%5D%20ClearFake%20%E6%BB%A5%E7%94%A8BSC%E6%99%BA%E8%83%BD%E5%90%88%E7%BA%A6%E6%89%98%E7%AE%A1%E5%8A%A0%E5%AF%86%E5%81%87Turnstile%E4%B8%8EClickFix%E6%94%BB%E5%87%BB.md)
- [【事件】 ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击](./%5B%E4%BA%8B%E4%BB%B6%5D%20ClickFix%20%E5%81%87Booking.com%E9%85%92%E5%BA%97%E5%AE%A2%E6%9C%8D%E8%AE%A2%E5%8D%95%E5%BC%82%E5%B8%B8%E4%B8%8E%E4%BD%8F%E5%AE%A2%E4%BA%8C%E6%AC%A1%E7%9B%97%E5%88%B7%E6%94%BB%E5%87%BB.md)
- [【事件】 ClickFix 假Google Meet与Zoom麦克风音频故障修复命令窃密](./%5B%E4%BA%8B%E4%BB%B6%5D%20ClickFix%20%E5%81%87Google%20Meet%E4%B8%8EZoom%E9%BA%A6%E5%85%8B%E9%A3%8E%E9%9F%B3%E9%A2%91%E6%95%85%E9%9A%9C%E4%BF%AE%E5%A4%8D%E5%91%BD%E4%BB%A4%E7%AA%83%E5%AF%86.md)
- [【事件】 ErrTraffic与ClearFake链上合约跨系统自适应ClickFix分发框架](./%5B%E4%BA%8B%E4%BB%B6%5D%20ErrTraffic%E4%B8%8EClearFake%E9%93%BE%E4%B8%8A%E5%90%88%E7%BA%A6%E8%B7%A8%E7%B3%BB%E7%BB%9F%E8%87%AA%E9%80%82%E5%BA%94ClickFix%E5%88%86%E5%8F%91%E6%A1%86%E6%9E%B6.md)
- [【事件】 Latrodectus接班IcedID假版权投诉与WebDAV_MSI及ClickFix加载器](./%5B%E4%BA%8B%E4%BB%B6%5D%20Latrodectus%E6%8E%A5%E7%8F%ADIcedID%E5%81%87%E7%89%88%E6%9D%83%E6%8A%95%E8%AF%89%E4%B8%8EWebDAV_MSI%E5%8F%8AClickFix%E5%8A%A0%E8%BD%BD%E5%99%A8.md)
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
