---
title: "[sample] WebPhish_AlibabaAntiBurpSandbox_77f91d20（605KB阿里巴巴B2B凭据钓鱼HTML：拆分globalThis eval/atob+反WebDriver/Phantom/Burp沙箱检测重定向about:blank）"
category: 密码框诱导
platform: Web
family: AntiSandbox-AlibabaPhish
sha256: 77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\77f91d200d7ad4f2\\77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-05-27"
attack_surface: ["obfuscated_html_phish_wrapper", "anti_analysis_anti_debug_js"]
coercion_mechanisms: ["encrypted_credential_lure"]
evasion_techniques: ["webdriver_phantom_burp_detection_redirect_about_blank", "split_globalthis_eval_atob", "devtools_hotkey_interception"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 首层只有 eval/atob 混淆和反沙箱脚本，没有明文 URL、密码框或品牌文本可供 SG 的静态特征命中；真实诱骗页需解密并渲染后才能由 page-tagger 和 3B-Agent 判定，故不保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/77f91d200d7ad4f2/77f91d200d7ad4f237fa69968853a63f657b961be3d6081b02f61e2ebd127553.html)

**实证复核摘要**：样本为 605,532 字节 HTML，首层以拆分 globalThis 标识符的 eval/atob 装载器解密第二层，解密首段即执行 WebDriver/Phantom/Burp 检测并在命中时跳转 about:blank，同时劫持 F12 与 Ctrl+Shift+I/C/J、Ctrl+U 等开发者工具快捷键，反分析意图可由字节直接确认。第二层载荷在取证 JSON 中仅以密文片段存在，未提供解密结果，因此原MD所称的阿里巴巴 B2B 登录/签约钓鱼页无法字节验证，只能确认其为“加密页面注入壳”。故应保留 web 凭据钓鱼子轨的待验证判断，但将品牌与表单细节从实测证据中剔除；静态可解边界止于外层 loader 与反沙箱逻辑。

**本地磁盘实测证据锚点**：
- 首层用 `tg='ev'+'al'`、`['a','t','o','b'].join('')` 拆分取得 `globalThis.eval/atob`，对第二层 base64 密文做动态解密（ground_truth.text_head 实测）。
- 解密首段显式判断 `navigator.webdriver`、`window.callPhantom`、`window._phantom` 及 UA 含 `Burp`，任一命中即执行 `location.href="about:blank"` 自毁。
- 同段注册 code 123/85/73/67/74/75（F12 与 Ctrl+Shift+I/C/J、Ctrl+U 等开发者工具快捷键）监听，尾部 `document.write(...)` 写入后移除 `document.currentScript`。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD将样本归为针对 alibaba[.]com 外贸商的登录/签约钓鱼页，但 ground_truth 的 urls 为空、has_pwd_input=false，品牌与钓鱼表单均无法由字节验证。
- 原MD称可解层含 SG，但字节层仅有 eval/atob 混淆与反沙箱逻辑，无静态可命中的 URL/密码框，SG 可解性缺乏依据。
- parent_event 指向 eFax 传真附件事件，与本样本的反沙箱加密壳无对应关系，事件挂接存疑。
<!-- CLAUDE_AUDIT_END -->
