---
title: "[事件] 印度假RTO_eChallan与mParivahan交通违章罚款APK借NP混淆与VPN会话劫持窃取网银凭据与OTP"
type: case-study
category: 密码框诱导
tags: [密码框诱导, Android, 交通违章钓鱼, RTO_eChallan, mParivahan, NP控制流混淆, VpnService, PackageInstaller投递, 银行卡与OTP窃取, 2026样本]
date_updated: 2026-12-06
---

# [事件] 印度假 RTO eChallan 与 mParivahan 交通违章罚款 APK 借 NP 混淆与 VPN 会话劫持窃取网银凭据与 OTP

> **核心威胁画像**：2025–2026 年在南亚（尤其是印度）大规模爆发的「**假交通违章电子罚单（RTO eChallan / mParivahan）**」恶意 APK 钓鱼集群。攻击者通过 WhatsApp、短信群发逼真的机动车违章罚款通知（附车牌号、限时缴纳威胁与 `RTO E CHALLAN.apk` / `MParivan.apk` 安装包），放弃传统臃肿的「冷启动即索要无障碍」高噪模式，转而演进为 **「极简一阶段 Dropper（仅 4–10 项权限、`targetSdk=35` + NP 8.0 控制流混淆 / 原生 `.so` 壳）→ 引导开启 `PackageInstaller.Session` 侧载或 `VpnService`（A8）→ 在假违章缴费页内诱导输入借记卡/信用卡、网银凭据、UPI PIN 并截获短信 OTP」** 的高隐蔽凭据收割范式。

---

## 一、典型攻击链与 UI 诱导机制

1. **政务权威恐吓引流（WhatsApp / SMS）**：向受害者发送冒充印度道路交通部（RTO / Parivahan Sewa）的电子罚单提醒，声称车辆因超速/违停被拍下罚款，必须在 24 小时内通过官方 App 查看违章照片并缴费，否则面临驾照扣分或滞纳金处罚，并直接投递名为 `RTO E CHALLAN (19).apk` 或 `MParivan.apk` 的侧载包。
2. **极简权限与强混淆规避端侧静检（Stage 1）**：
   - 在 2026 年实测样本中，一阶段载体刻意把权限压缩至 **4–10 项**（不申请 `READ_SMS` 与 `AccessibilityService`），配合 `targetSdk=35` 伪装合规新应用，并通过国产逆向/加固工具 **NP Manager 8.0 控制流混淆**（`assets/protected_by_np/ApkControlFlowConfusion_8.0_*.txt`）或自定义原生壳（`libsubungual.so`）遮蔽明文代码与资源。
3. **A3 未知来源安装 / A8 VPN 会话接管（Stage 2）**：
   - 启动后借助 `PackageInstaller.Session`（`REQUEST_INSTALL_PACKAGES`）以「更新交通查询插件/安全校验模块」为借口拉起二阶段窃密包安装，或以「建立政务加密通道查询违章记录」诱导受害者点击确认系统 **`VpnService`（A8）** 连接授权，劫持设备流量并绕过短信监控告警。
4. **假政务违章缴费表单与 OTP 转发闭环（Stage 3）**：
   - 在伪装的违章查询与在线缴款页面中，诱导受害者输入手机号、银行卡号/有效期/CVV、网银登录口令或 UPI/ATM PIN 码进行「小额（如 1–500 卢比）违章核验支付」，同时二阶段载荷在后台截获银行 OTP 验证短信与推送通知并外发至攻击者服务端，瞬间完成账户资金盗刷。

---

## 二、核心检测与拦截要点（SG / HSDR / page-tagger / 3B Agent）

- **SG 静态图谱**：对假冒政务/交通服务名称（`RTO eChallan`、`mParivahan`、`Traffic Challan`）却使用自签伪造 Google 证书（`O=Google, L=Mountain View` 非官方指纹）或无序随机主体证书、且混入 **`assets/protected_by_np/ApkControlFlowConfusion_*`** 工具水印的 APK 直接标黑。
- **HSDR 高敏行为识别**：重点监控低权限政务/查询类侧载 APK 发起 **`VpnService.prepare()`（A8）** 与 **`PackageInstaller.Session`（A3）** 的组合行为链，在二阶段安装或 VPN 通道建立前阻断。
- **page-tagger / 3B Agent**：当非官方应用市场来源的「交通违章/罚款查询」App 界面内同时出现 **「要求缴纳小额验证费/输入银行卡完整要素与网银密码/UPI PIN」** 或引导安装外部更新 APK 时，立即触发高危凭证钓鱼强阻断。

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Veltrix_2026mParivahan_SDK35_d99d7150|[sample] Android_Veltrix_2026mParivahan_SDK35_d99d7150（2026-12-03 Veltrix Android 15印度假交通罚款NxtGen mParivahan：14权限零无障碍+VPN+InMemoryDexLoader）]]（`sha256:d99d71501fda` · 本地实样已落盘）

- [`[sample] RTO_eChallan_com.tjmonh.android_d17d2f0a.md`](./samples/%5Bsample%5D%20RTO_eChallan_com.tjmonh.android_d17d2f0a.md) — **2026-01 实测样本**（`com.tjmonh.android` / `RTO eChallan`，`targetSdk=35`，仅 4 项权限，伪造 Google 山景城自签证书 + NP Manager 8.0 控制流混淆水印 + `VpnService` + `PackageInstaller.Session` 极简双轨 Dropper）
- [`[sample] MParivahan_com.eldubf.homwor7ganic_44b5086d.md`](./samples/%5Bsample%5D%20MParivahan_com.eldubf.homwor7ganic_44b5086d.md) — **2026-06 实测样本**（`com.eldubf.homwor7ganic` / `MParivan.apk`，12.4 MB 原生库 `libsubungual.so` 强加壳 + 桌面伪装名 `Completedness` + `REQUEST_INSTALL_PACKAGES` + 电池优化保活投递器）
