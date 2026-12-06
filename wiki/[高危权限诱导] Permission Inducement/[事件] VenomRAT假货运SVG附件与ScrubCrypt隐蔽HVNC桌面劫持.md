# [事件] VenomRAT 假货运 SVG 附件与 ScrubCrypt 隐蔽 HVNC 桌面劫持

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2025 · 拉丁美洲（TA558）、西欧与北美酒店业（2025 年 11 月 Operation Endgame 查封并逮捕主嫌）
* **涉事软件与样本**：`VenomRAT`（货运发票 SVG `INV0ICE_#TBSBVS0Y3BDSMMX.svg` 浏览器内释放同名 `.zip`、混淆加载器 `ScrubCrypt`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 发送仿冒税务机构、货运送达发票、客户投诉或酒店预订平台的钓鱼邮件（附带 `.svg` 矢量图附件绕过传统邮件网关）。 | **【假货运送达发票与酒店客户投诉诱饵】**<br>（一手报告以截图展示，未逐字转写） |
| **2. 诱导进入/下载** | 用户双击 `.svg` 后自动在浏览器中打开并静默触发 HTML 走私释放 `.zip` 压缩包，或通过 ClickFix 假验证引导执行脚本。 | — |
| **3. 端内强迫交互** | 经 `ScrubCrypt` 混淆批处理落地 `VenomRAT` 主体，绕过终端防护建立隐蔽远控会话。 | — |
| **4. 盗刷/收割** | 按需从 C2 拉取 HVNC（隐藏虚拟桌面）与窃密插件，在受害者毫无察觉的后台桌面上直接操作网银与企业系统。 | — |

### 汇聚信源与样本
* [Proofpoint: Security Brief — VenomRAT Is Defanged in Operation Endgame (2025-11)](https://www.proofpoint.com/us/blog/threat-insight/security-brief-venomrat-defanged)
* [FortiGuard Labs: ScrubCrypt Deploys VenomRAT with an Arsenal of Plugins](https://www.fortinet.com/fr/blog/threat-research/scrubcrypt-deploys-venomrat-with-arsenal-of-plugins)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] WinPS1_VenomRAT_2026Oct_AesManagedEncrypted_925b2e20|[sample] WinPS1_VenomRAT_2026Oct_AesManagedEncrypted_925b2e20（2026-10-09 VenomRAT极简2.5KB AES加密内存加载器encrypted.ps1：AesManaged动态解密规避静态查杀执行HVNC远控）]]（`sha256:925b2e20881a` · 本地实样已落盘）
- [[samples/[sample] WebSVG_GoogleRedirectDiscordCDN_8f37fe69|[sample] WebSVG_GoogleRedirectDiscordCDN_8f37fe69（2025-02 314KB劳动法庭传票SVG串联Google开放跳转与Discord CDN双合法信誉域分发木马）]]（`sha256:8f37fe69bb04` · 本地实样已落盘）
- [[samples/[sample] WebSVG_BitbucketJudicialDrop_c663e71e|[sample] WebSVG_BitbucketJudicialDrop_c663e71e（2025-06 996KB司法传票SVG滥用合法Bitbucket Downloads直链分发恶意载荷与随机UUID防重）]]（`sha256:c663e71ee3a5` · 本地实样已落盘）
- [[samples/[sample] WebSVG_DCRat_2MBJudicialBlob_c924fc4c|[sample] WebSVG_DCRat_2MBJudicialBlob_c924fc4c（2025-09 2.42MB巨型哥伦比亚民事法庭传票SVG：离线Blob整包走私DCRat远控木马）]]（`sha256:c924fc4c8bb8` · 本地实样已落盘）
- [[samples/[sample] WebSVG_MaerskBillOfLadingBlob_bc2db918|[sample] WebSVG_MaerskBillOfLadingBlob_bc2db918（121KB仿马士基海运提单MAEU109755452_Bill_of_Lading SVG：假文件生成进度条+客户端Blob走私）]]（`sha256:bc2db918859e` · 本地实样已落盘）
- [[samples/[sample] WebSVG_SpanishLoremIpsumObf_88323157|[sample] WebSVG_SpanishLoremIpsumObf_88323157（2026-07 92.8KB西语文档通知SVG：大量Lorem Ipsum文本投毒+CDATA内联JS数组混淆走私）]]（`sha256:88323157e906` · 本地实样已落盘）
