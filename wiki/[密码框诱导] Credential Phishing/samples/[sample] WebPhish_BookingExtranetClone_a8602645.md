---
title: "[sample] WebPhish_BookingExtranetClone_a8602645（154KB像素级克隆Booking.com酒店Extranet后台订单页Mantra Bunbury与拆分字符串/api/event遥测）"
category: 密码框诱导
platform: Web/HTML
family: BookingExtranet-Phish
sha256: a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a8602645ad4c7a9d\a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-05-27"
attack_surface:
  - web_saas_hotel_extranet_clone
  - web_credential_and_session_phishing
coercion_mechanisms:
  - pixel_perfect_booking_extranet_reservation_lure
evasion_techniques:
  - split_string_api_event_beacon
  - real_booking_extranet_res_id_and_hotel_id_context
  - 154kb_full_spa_asset_clone
solvable_layers:
  - page-tagger
  - 3B-Agent
  - HSDR
parent_event: "[事件] Booking.com高仿登录流钓鱼域名三年激增122%套取凭证与支付卡.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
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
