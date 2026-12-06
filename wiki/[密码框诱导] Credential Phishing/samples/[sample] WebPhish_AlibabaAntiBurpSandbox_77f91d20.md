---
title: "[sample] WebPhish_AlibabaAntiBurpSandbox_77f91d20（605KB阿里巴巴B2B凭据钓鱼HTML：拆分globalThis eval/atob+反WebDriver/Phantom/Burp沙箱检测重定向about:blank）"
category: 密码框诱导
platform: Web/HTML
family: AntiSandbox-AlibabaPhish
sha256: 77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\77f91d200d7ad4f2\77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-05-27"
attack_surface:
  - web_b2b_credential_phishing_html
  - anti_analysis_js_cloak
coercion_mechanisms:
  - alibaba_trade_account_signin_lure
evasion_techniques:
  - navigator_webdriver_phantom_and_burp_ua_cloaking
  - split_globalthis_eval_and_atob_array_join
  - 605kb_multi_layer_obfuscated_html
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
---

# [sample] WebPhish_AlibabaAntiBurpSandbox_77f91d20（605KB阿里巴巴B2B凭据钓鱼HTML：拆分globalThis eval/atob+反WebDriver/Phantom/Burp沙箱检测重定向about:blank）

> **一句话画像**：605.5 KB 多层混淆 B2B 钓鱼 HTML 实样：首层通过 `tg='ev'+'al'; dq=['a','t','o','b'].join('')` 动态调用 `globalThis[tg](globalThis[dq](...))` 规避静态特征，解密二层首先执行 **反自动化与反代理检测**——凡检测到 `navigator.webdriver`、`callPhantom`、`_phantom` 或 UA 含 `Burp` 即立即跳转 `about:blank`，否则释放针对 `alibaba[.]com` 外贸商的凭据钓鱼页。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `AntiSandbox-AlibabaPhish` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.html` / `2026-05-27` / `605,532` 字节 |
| 静态脚本与结构特征 | `js_obf` |
| 本地解包实体路径 | [77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/77f91d200d7ad4f2/77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\77f91d200d7ad4f2\77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.html`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.zip`) |
| 挂载主事件档案 | [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **实测解码反 Burp/Selenium 门控**：直接解码内嵌 Base64 载荷提取完整沙箱指纹判断逻辑，实证现代 Web 钓鱼套件已普遍前置无头浏览器与安全代理规避，需依赖端侧真实渲染态 `page-tagger` 识别。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_b2b_credential_phishing_html, anti_analysis_js_cloak`
  - 诱导/胁迫机制：`alibaba_trade_account_signin_lure`
  - 规避与对抗特征：`navigator_webdriver_phantom_and_burp_ua_cloaking, split_globalthis_eval_and_atob_array_join, 605kb_multi_layer_obfuscated_html`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。
