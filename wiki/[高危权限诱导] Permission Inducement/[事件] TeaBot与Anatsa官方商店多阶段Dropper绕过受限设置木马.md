# [事件] TeaBot / Anatsa 官方商店多阶段 Dropper 绕过 Android 13 受限设置木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2023–2025 · 英国、德国、西班牙、美国、芬兰、韩国、新加坡等（覆盖 650–800+ 家金融机构）
* **涉事软件与样本**：`TeaBot / Anatsa`（Google Play 伪装 PDF/二维码/清理 Dropper：`com.appandutilitytools.fileqrutility`、`com.ultimatefilesviewer.filemanagerwithpdfsupport`，最终载荷 `com.nfctnofxy.tmzcwkcjd`，单波次安装量超 10 万+）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 以功能完全正常的 PDF 阅读器、文档查看器或手机清理工具上架 Google Play 并刷榜冲至热门前列，潜伏约一周后推送恶意配置更新（按国家与三星/Android 13 机型精准放行）。 | — |
| **2. 诱导进入/下载** | 借助官方商店安装信任链，以清理耗电应用或“应用更新”为由诱导开启无障碍或安装二阶段载荷，**直接绕过 Android 13+ 对侧载应用禁用无障碍的「受限设置（Restricted Settings）」拦截**。 | **【以休眠耗电应用为由诱导开启无障碍】**<br>清理类 Dropper 诱导开启无障碍理由：「hibernate draining apps」 |
| **3. 端内强迫交互** | 最终载荷采用损坏 ZIP 压缩头抗静态分析，内存动态加载 DEX 后上报本机银行列表，命中目标银行 App 即弹出启用 JSI 的高仿 WebView 登录覆盖层并同步开启无障碍键盘记录。 | — |
| **4. 盗刷/收割** | 结合凭据窃取与端侧自动化远控（DTO）在受害者本机发起多国银行账户资金转移。 | — |

### 汇聚信源与样本
* [ThreatFabric: Anatsa Trojan Returns — Targeting Europe and Expanding Its Reach (2024-02)](https://www.threatfabric.com/blogs/anatsa-trojan-returns-targeting-europe-and-expanding-its-reach)
* [Zscaler: Technical Analysis of Anatsa Campaigns Active in Google Play Store (2024-05)](https://www.zscaler.com/jp/blogs/security-research/technical-analysis-anatsa-campaigns-android-banking-malware-active-google)
* [Zscaler: Android Document Readers and Deception — Tracking Latest Updates to Anatsa (2025)](https://www.zscaler.com/jp/blogs/security-research/android-document-readers-and-deception-tracking-latest-updates-anatsa)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_WiFiQRScanner_SDK33SessionDropper_c2d2a636|[sample] Android_WiFiQRScanner_SDK33SessionDropper_c2d2a636（WiFi QrCode Password scanner 16权限SDK 33零无障碍Session投放器：伪Google Inc.证书）]]（`sha256:c2d2a636a84e` · 本地实样已落盘）
- [[samples/[sample] Android_XFileManager_ZeroA11ySessionDropper_b45edcbd|[sample] Android_XFileManager_ZeroA11ySessionDropper_b45edcbd（X-File Manager 17权限零无障碍Session投放器：伪Google Inc.证书+多语种隐私保险箱诱饵）]]（`sha256:b45edcbdfe9a` · 本地实样已落盘）
- [[samples/[sample] Android_MisterCleaner_ZeroA11ySessionDropper_8f9b45c6|[sample] Android_MisterCleaner_ZeroA11ySessionDropper_8f9b45c6（Mister Phone Cleaner 21权限零无障碍Session投放器：PackageInstaller绕受限设置+动态DEX）]]（`sha256:8f9b45c674d0` · 本地实样已落盘）
- [[samples/[sample] Android_TeaBot_Blank9ActivitiesNPCert_47bb7f85|[sample] Android_TeaBot_Blank9ActivitiesNPCert_47bb7f85（TeaBot/Anatsa二维码插件马甲：南京NP证书+9个业务Activity全部空label+无描述全权无障碍）]]（`sha256:47bb7f855cdf` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_FileVoyager_SessionDropper_618ee1e7|[sample] Android_FileVoyager_SessionDropper_618ee1e7（FileVoyager 17权限零无障碍Session投放器：伪造Google Inc.签名+PackageInstaller会话绕过受限设置）]]（`sha256:618ee1e79a92` · 本地实样已落盘）

- [`[sample] TeaBot_com.stone.observe_767c218b.md`](./samples/%5Bsample%5D%20TeaBot_com.stone.observe_767c218b.md) — 静态反射注入壳 + 真机 UTG 实测（`BaseDexClassLoader.pathList` 注入 + `res/xml/asclllservizio.xml` 空白描述 + 真机曝光一比一克隆三星 One UI 无障碍菜单假页；并对照 2023-06 变体 `554e71b4` NP Manager 南京证书与 QQ 邮箱/HMS 诱饵资源）
- [[[sample] TeaBot_TikTokQRScanner_c3c7df12]] — 真机 UTG 实测 TeaBot/Anatsa 样本，基于 TikTok 代码库改头换面伪装成 `QR-Code Scanner: Add-On`（包名 `com.bracket.original`），刻意把 5 个 Activity 与无障碍服务标签置空以挤出提示，运行期解密 `mitggS.json` 借 `DexClassLoader` 注入真实远控。
- [[[sample] TeaBot_PDFAISixBlankActivities_2211e5b7]] — Pool-02 实测 **TeaBot** 商店工具壳样本（`PDF AI: TEXT RECOGNISER`），将无障碍服务及全部 6 个业务 Activity 的 `android:label` 统统置为空字符串且省略 `android:description`，启动即经 `com.hboso.flixxi` 壳类反射注入加密二阶段 DEX。
