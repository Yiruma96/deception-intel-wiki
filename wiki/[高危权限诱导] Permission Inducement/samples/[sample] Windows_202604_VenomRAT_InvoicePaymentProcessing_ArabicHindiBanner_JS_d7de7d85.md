---
type: sample-analysis
title: "Windows 2026-04 VenomRAT（首次入库商业远控家族）付款发票 Invoice_PaymentProcessing_INV-26.js（阿拉伯语+印地语方框横幅注释伪装多语种混淆实样）"
track: "高危权限诱导"
platform: "Windows"
family: "VenomRAT-MultiScriptBanner-JS"
sha256: "d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26"
sample_date: "2026-04-14"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d7de7d851061a99e/d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26.zip"
parent_page: "[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "Windows-Commercial-RAT"]
coercion_mechanisms: ["b2b-invoice-payment-processing-js-lure"]
evasion_techniques: ["arabic-hindi-box-comment-header-obfuscation", "wscript-jscript-multi-stage-decode"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-04 VenomRAT（首次入库商业远控家族）付款发票 Invoice_PaymentProcessing_INV-26.js（阿拉伯语+印地语方框横幅注释伪装多语种混淆实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`VenomRAT-MultiScriptBanner-JS` | 关联事件页：[[[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26` |
| **归档 SHA-256（MalwareBazaar）** | `d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26` |
| **原始样本名 / 格式 / 体积** | `Invoice_PaymentProcessing_INV-26041420-001.js` / `js` / `235,190` bytes |
| **捕获时间 / 家族标签** | `2026-04-14` / `VenomRAT` |
| **本地解压样本路径（永久留存）** | [d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d7de7d851061a99e/d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26.js) |
| **本地原始加密归档（永久留存）** | [d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-04-14 实时捕获的 **全库首例商业开源派生远控 `VenomRAT`（以 HVNC 后台隐蔽桌面、密码窃取与剪贴板劫持闻名）** 财务付款单诱饵 **`Invoice_PaymentProcessing_INV-26.js`**。样本在脚本头部加入由阿拉伯语与印地语混合组成的方框横幅注释（`// ■ موارد البوابة العربية // █ हिंदी स्थान`）模拟多语种国际化配置头以规避单一语种静态特征，诱骗企业出纳双击后由 `wscript.exe` 解码拉起 `VenomRAT` 全面控制终端与隐藏桌面。

### 实测字节级取证证据
- 阿/印双语方框注释与商业发票诱饵铁证：`Invoice_PaymentProcessing_INV-26.js` 头部检出 `// ■ موارد البوابة العربية // █ हिंदी स्थान` 多语种伪本地化横幅。

## 3. 端到端诱骗与执行链条

以财务付款处理单据 `Invoice_PaymentProcessing_INV-26.js` 诱骗双击 -> `wscript.exe` 解析运行并内存加载 `VenomRAT` -> 开启 HVNC 后台控屏与凭据窃密。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 剥离多语种伪注释后对发票命名 `.js` 触发静态高危判黑；`HSDR` 阻断 `wscript.exe` 派生 PowerShell 或创建隐藏虚拟桌面。
