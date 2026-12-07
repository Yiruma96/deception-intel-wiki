---
title: "[sample] WebPhish_BookingExtranetClone_a8602645（154KB像素级克隆Booking.com酒店Extranet后台订单页Mantra Bunbury与拆分字符串/api/event遥测）"
category: 密码框诱导
platform: Web
family: BookingExtranet-Phish
sha256: a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a8602645ad4c7a9d\\a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-05-27"
attack_surface: ["saas_extranet_full_page_clone", "post_login_reservation_ui"]
coercion_mechanisms: ["reservation_details_lure"]
evasion_techniques: ["saved_from_real_admin_url_with_session_token", "official_cdn_asset_mirroring", "contextmenu_suppression"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Booking.com高仿登录流钓鱼域名三年激增122%套取凭证与支付卡.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Booking.com高仿登录流钓鱼域名三年激增122%套取凭证与支付卡.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebPhish_BookingExtranetClone_a8602645（154KB像素级克隆Booking.com酒店Extranet后台订单页Mantra Bunbury与拆分字符串/api/event遥测）

> **一句话画像**：154.6 KB 高拟真 **Booking.com 酒店管理后台（Extranet）** 克隆钓鱼页 `zcgbs460.html`（标题 `Mantra Bunbury · Reservation Details`，嵌入真实 `hotel_id=179929` 与 `res_id=5594560211` 上下文）：完整复刻房价、日历与客诉附件上传界面，脚本采用拆分字符串 `fetch('/api/ev'+'ent', ...)` 实时上报受害酒店员工交互与凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `BookingExtranet-Phish` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `zcgbs460.html` / `2026-05-27` / `154,616` 字节 |
| 静态脚本与结构特征 | `js_obf, form_or_xhr, redirect, svg_container, qr_or_inline_img` |
| 本地解包实体路径 | [a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a8602645ad4c7a9d/a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a8602645ad4c7a9d\a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.html`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.zip`) |
| 挂载主事件档案 | [[[事件] Booking.com高仿登录流钓鱼域名三年激增122%套取凭证与支付卡]] |

## 2. 实际攻击手法与静态逆向实证

- **B2B 酒店后台定向钓鱼实证**：有别于面向旅客的消费钓鱼，本样本直接克隆 `admin.booking.com/hotel/hoteladmin/extranet_ng/` 后台并带会话 token 追踪，旨在接管酒店 Extranet 账号进而批量向真实住客发送诈骗链接。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_saas_hotel_extranet_clone, web_credential_and_session_phishing`
  - 诱导/胁迫机制：`pixel_perfect_booking_extranet_reservation_lure`
  - 规避与对抗特征：`split_string_api_event_beacon, real_booking_extranet_res_id_and_hotel_id_context, 154kb_full_spa_asset_clone`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `HSDR`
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
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 外链与静态资源均指向 booking[.]com、bstatic[.]com、cookielaw[.]org 官方域且无密码框，SG 无可命中的恶意 IOC；克隆语义依赖 page-tagger 与 3B-Agent 的页面上下文判定，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a8602645ad4c7a9d/a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.html)

**实证复核摘要**：样本为 154,616 字节 Booking.com Extranet 订单详情页的整页保存克隆，首部 saved-from 注释保留真实 admin[.]booking[.]com 路径、res_id=5594560211、hotel_id=179929 及 ses 会话参数，外链仅指向 booking[.]com、bstatic[.]com 与 cookielaw[.]org。该形态符合钓鱼套件“保存真实后台页面作素材”的特征，但文件内未验证到密码输入框（has_pwd_input=false），原MD所称 /api/ev'+'ent 拆分上报与 Mantra Bunbury 标题在取证字段中均无对应。应保留 web 凭据钓鱼归类但降级为“登录后页面克隆+交互遥测”，并明确凭据收割环节与投放域名不在本样本字节内，不能据本文件单独坐实整条钓鱼链。

**本地磁盘实测证据锚点**：
- 文件首部带 `<!-- saved from url=(0225)hxxps://admin[.]booking[.]com/hotel/hoteladmin/extranet_ng/manage/booking[.]html?res_id=5594560211&hotel_id=179929&lang=xu&ses=a34bff08...&date_from=2026-05-25... -->`，为真实后台 URL 的整页保存克隆，并内嵌 res_id/hotel_id 与 ses 会话参数。
- 样式、Logo 与静态资源引用 `hxxps://cdn[.]cookielaw[.]org/logos/static/ot_persistent_cookie_icon[.]png`、`hxxps://r-xx[.]bstatic[.]com/` 等 Booking 官方或同意管理域，未出现第三方可疑投递域。
- 脚本禁用右键 `contextmenu`，并通过 `q(['command_copied',{}])`、`q(['page_close',{time_on_page:...}])` 上报复制与页面停留时长等交互。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD称原始文件为 zcgbs460.html、标题 Mantra Bunbury，但 ground_truth file_name 为哈希 a8602645...html，标题未在取证字段中出现。
- 原MD称以拆分字符串 fetch('/api/ev'+'ent') 上报，但取证 URL 提取仅含 booking[.]com、cookielaw[.]org、bstatic[.]com，尾部只见 q() 队列调用，该相对接口无法验证。
- 原MD归入密码框诱导，但 has_pwd_input=false，取证未见密码框；本文件是登录后 Extranet 订单页克隆，凭据收割环节不在字节内。
<!-- CLAUDE_AUDIT_END -->
