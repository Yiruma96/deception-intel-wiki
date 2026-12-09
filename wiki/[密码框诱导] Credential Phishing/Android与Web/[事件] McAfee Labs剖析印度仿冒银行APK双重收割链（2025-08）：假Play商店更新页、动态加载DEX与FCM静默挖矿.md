# [事件] McAfee Labs剖析印度仿冒银行APK双重收割链（2025-08）：假Play商店更新页、动态加载DEX与FCM静默挖矿

* **攻击类型**：Android 仿冒金融应用侧载钓鱼 / 假商店更新页掩护与 FCM 远程静默挖矿双重收割
* **活跃时间与地区**：2025 年 8 月 4 日披露 · 主要针对印度及印地语金融用户（其余地区仅见零星检测；原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：仿冒品牌及钓鱼域名包括 `SBI Credit Card`（`hxxps://www.sbi.mycardcare[.]in`，SHA-256: `2c1025c92925fec9c500e4bf7b4e9580f9342d44e21a34a44c1bce435353216c`）、`ICICI Credit Card`（`hxxps://icici.mycardcare[.]in`，SHA-256: `b01185e1fba96209c01f00728f6265414dfca58c92a66c3b4065a344f72768ce`）、`Axis Credit Card`（`hxxps://axis.mycardcare[.]in`，SHA-256: `80c6435f859468e660a92fc44a2cd80c059c05801dae38b2478c5874429f12a0`）、`IndusInd Credit Card`（`hxxps://indusind.mycardcare[.]in`，SHA-256: `59c6a0431d25be7e952fcfb8bd00d3815d8b5341c4b4de54d8288149090dcd74`）、`Kotak Credit Card`（`hxxps://kotak.mycardcard[.]in`，SHA-256: `40bae6f2f736fcf03efdbe6243ff28c524dba602492b0dbb5fd280910a87282d`）；云控触发通道 `Firebase Cloud Messaging`（FCM 账号 `469967176169`，已由 Google 封禁）；挖矿组件 `XMRig`（RandomX 算法挖掘 Monero/XMR，伪装为 `.so` 扩展名加密二进制）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方资源热链钓鱼站诱导侧载

* **行为序列与强迫交互**：
  1. 攻击者持续批量搭建仿冒 SBI Card、Axis Bank、IndusInd Bank、ICICI、Kotak 等印度金融机构的钓鱼网页。
  2. 网页直接引用官方站点的图片与 JavaScript 资源以假乱真，仅额外注入下载按钮诱导用户在 Google Play 之外侧载恶意 APK。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼网页按钮文案】**
> * `"Get App"` / `"Download"`（“获取应用” / “下载”）

#### 阶段 2：首屏伪装 Google Play 更新页并动态解密 DEX

* **行为序列与强迫交互**：
  1. 恶意释放器应用启动后，首屏展示酷似 Google Play Store 的更新页面，诱导用户误以为正在执行正规版本升级。
  2. 后台利用 XOR 密钥解密 `assets` 目录内嵌的一阶段加载器 DEX 并动态载入内存，再由加载器方法解密并加载二阶段恶意载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 首屏界面伪装成 Google Play Store 页面，提示用户需要更新当前应用。

#### 阶段 3：高仿银行卡信息表单收割与 48 小时拖延安抚

* **行为序列与强迫交互**：
  1. 二阶段载荷激活高仿金融App界面，诱导受害者依次录入姓名、银行卡号、CVV 安全码与卡片有效期并实时回传 C2。
  2. 提交后页面跳转至纯属虚构的卡片管理界面（各项按钮均无真实功能），并提示“48 小时内收到确认邮件”以延迟用户警觉与止损。
* **真实诱骗原话 / 界面文案**：

> **【伪造卡片管理页安抚文案】**
> * `"You will receive email confirmation within 48 hours"`（“您将在 48 小时内收到确认邮件”）

#### 阶段 4：FCM 推送唤醒并执行 XMRig 静默挖矿

* **行为序列与强迫交互**：
  1. 恶意应用清单中声明的 Firebase 消息服务在接收特定 FCM 远程推送后从休眠状态唤醒。
  2. 二阶段代码轮询 3 个硬编码 URL 下载加密的 `.so` 后缀二进制文件，解密后直接作为独立可执行程序以 XMRig 命令行参数在后台静默挖掘门罗币（Monero）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **两阶段 XOR 动态加载规避静态审计**：主 APK 本身不包含显式恶意逻辑，而是将一阶段加载器 DEX 与二阶段核心载荷加密藏匿于 `assets` 目录中，运行期经 XOR 解密逐级注入内存，显著削弱常规静态特征匹配效果。
* **滥用 FCM 潜伏与非规范二进制拉起**：样本借助合法 Firebase Cloud Messaging 作为休眠唤醒开关，降低常驻网络心跳暴露风险；在下载加密载荷时伪装原生库 `.so` 后缀，却绕开常规原生库加载流程，直接通过 Java `ProcessBuilder` 传入矿池与币种参数拉起独立 XMRig 进程。
* **防御检测要点**：端侧应对非商店来源金融 APK 加强侧载管控，重点监测从 `assets` 动态加载 DEX 后紧接采集银行卡全要素的行为，以及由应用进程经 `ProcessBuilder` 执行外部下载 `.so` 文件并伴随异常 CPU 算力占用的特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Malware Targets Indian Banking Users to Steal Financial Info and Mine Crypto - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-malware-targets-indian-banking-users-to-steal-financial-info-and-mine-crypto)
