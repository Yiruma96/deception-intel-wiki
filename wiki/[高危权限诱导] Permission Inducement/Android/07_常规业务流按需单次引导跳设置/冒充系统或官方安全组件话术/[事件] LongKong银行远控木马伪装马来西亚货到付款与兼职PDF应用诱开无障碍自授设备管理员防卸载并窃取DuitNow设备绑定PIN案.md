# [事件] LongKong银行远控木马伪装马来西亚货到付款与兼职PDF应用诱开无障碍自授设备管理员防卸载并窃取DuitNow设备绑定PIN案

* **攻击类型**：银行远控木马（Banking RAT） · 非商店侧载与无障碍权限滥用 · 覆盖钓鱼与本机设备绑定审批绕过
* **活跃时间与地区**：2026年7月–9月主波次活跃（关联2025年同源波次及2026年6月 `MA-1451.062026` 前序活动） · 马来西亚（针对当地淘汰短信 OTP 后转向本机应用内审批 Secure TAC 与6位交易 PIN 的银行体系） · 原文未披露具体受害人数或涉案总额，指出前三阶段可在5分钟内完成，资金常在数分钟内经 DuitNow 与多层钱骡账户转出且常高于追回阈值
* **涉事软件与样本**：
  * **恶意家族**：`LongKong` Android RAT 变种
  * **伪装应用与包名**：`MaxTagCOD` / `Delivery4U` / `Delivery4U Service` / `Service4U` / `DanaFinancial` / `Providence Lending`（仿冒 `com.huawei.appmarket`、`com.vivo.appstore` 或 Amazon 应用）；`PDF Reader` / `PDF X`；`GetApp Updater`（`com.portgo`）；`GetApp-Updater`（`zdt.mfhfnc.szsyig`）；`mParivahan`（`com.aefyr.sai`）；`RT0-eChallan`（`com.huble`）；另见关联代理包名 `com.sysutil.svc`、`solve.burton.retrieve`、`validator.prober.stabilizer` 及 2025 年波次包名 `com.TH3HARRY.`
  * **代表样本 SHA-256**：`802fdba519e9dda8a2b2ef7ac154eb6fb0b0d8b0b18b5122738dab86e8ba010b`（`CraxsPDF_eddf8068.apk`）、`bc20b965e0aa1dec23ca8ccefd651e4d7c51b338689ad58b3b5ceee55b6ce64b`（`PDFUPDATE_9d065c6d.apk`）、`80dab27261f20a12d4b1ca49efdfb1fb904d5178fbdae5d46b99f388abfe029c`（`Delivery4ucod`）、`31df07b8b71df8a8e317b76aff60217fcac8d4c466561da214ccb5841ea9c6fa`（`Delivery4ucodVV`）、`d25cc6d9901c7cad2708799770e041ea3a7423d366baf6d8305188a9f4f55217`（`MaxtagCOD`）、`7367118316179f63de6195417727192e2388d6ac976258f44c0ff3c7359c6bbe`（`Service4u`）、`5db4b6ef75104f45f06eeecc7154616fa8bf4f38db30b3d911727a840376fcf2`（`Delivery4ucod-Huwa`）、`5bc9ac2c4dc20febd94b6d5254d97dab8d2040ff90031d1715e44b531914429c`、`58b8a34da839993ae3d1d7420f476e49ee9a83f902af468a0365f8a5944f8165`、`ce10200b5375d3e84948e6b1cb8dc416cc62fff8ceb98bc5e25b46ddd368fbdf`、`02939fed6a0b071353e3651c0a6a82364c734bdb9a980151bdc0465c82a49abd`、`e5da510c7ed59432f11532709cbc40f8e7c2d6878e313122937e782f2d199edb`、`3321ca3b5e123c97ddc143fce917c0382bfc385419bdf81c82459cc97baddafe`、`c76566cbf1ca90ef67090d7aec54e6ffec9bacff537a3d368beadaed89b92920`、`b471e02831308ce2c7b45f28a60e45124d778223a7f2c0d0f586102e2f74883b`、`419182e2bdc9cf411ea3d5f71c31010d64666c6c4474f48e985de7a4dfba71e6`
  * **分发与 C2 基础设施**：`140.99.130[.]228`（主 C2 及 `hxxp://140.99.130[.]228/<16-hex>/` 诱饵下载）、`38.247.64[.]147`、`202.155.10[.]165`、`78.159.110[.]42`、`95.215.108[.]9`（2025年波次）、`209.92.170[.]40`、`142.91.101[.]182`（设备注册）；明文 HTTP 通信
  * **高危权限与能力**：无障碍服务（Accessibility service）、设备管理员（Device Administrator）、屏幕叠加覆盖、短信读写、远程屏幕串流（含绕过银行安全标志与黑屏遮罩）、无线调试 ADB 配对、摄像头/定位/文件访问；支付通道为 `DuitNow` 等即时转账体系

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. 攻击者通过 Facebook 广告与 WhatsApp 链接投放兼职招聘、货到付款（COD）特惠商品、快递派送、促销优惠、贷款/电子钱包优惠及 PDF 阅读器或系统更新等诱饵，引导目标脱离官方应用商店并转向外部基础设施。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导下载与伪装侧载

* **行为序列与强迫交互**：
  1. 链接指向攻击者租用云服务器或公开代码托管仓库中的恶意安装包；受害者按引导启用“允许安装未知来源应用”并完成侧载。
  2. 应用在终端上伪装为系统组件或厂商官方应用商店应用（如仿冒华为应用市场或 vivo 应用商店）以降低警惕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导开启无障碍权限与防卸载加固

* **行为序列与强迫交互**：
  1. 应用启动后以验证设备或完成配置为借口，引导用户授予高特权的 Android 无障碍服务权限（前三阶段整体在五分钟内完成）。
  2. 获取无障碍能力后，木马在后台完成远控组件驻留，利用自管理能力隐藏或篡改桌面图标、自设设备管理员权限以抗拒卸载，并在用户尝试撤销授权时自动重新赋权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诱导用户启用无障碍服务时声称用于 "verify the device"（验证设备）或 "finish setup"（完成设置）。

#### 阶段 4：覆盖钓鱼、本机隐蔽控屏与资金盗转

* **行为序列与强迫交互**：
  1. 载荷持续监测银行应用启动，在真机网银界面上层叠加高仿登录覆盖页，窃取用户名、身份证号（IC number）、密码及 6 位交易 PIN，并同步拦截短信 OTP 及记录键盘输入。
  2. 攻击者借助明文 HTTP 回连的远控通道发起操作，通过黑屏模式掩盖屏幕活动并利用绕过银行安全限制的实时投屏，在受害者已绑定注册的授信设备上直接发起并批准应用内转账，经 DuitNow 及多层钱骡账户迅速转移资金。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MyCERT Advisory MA-1482.102026: Active LongKong Android Banking Trojan Campaign Targeting Malaysians via Sideloaded Apps](https://mycert.org.my/portal/advisory?id=MA-1482.102026)
