# [事件] 波兰CERT Polska 2026年3月剖析FvncBot银行木马伪装Alior与Paribas银行以Setup Required诱导开启无障碍并支持四态覆盖层

* **攻击类型**：高危权限诱导 · 仿冒银行安全令牌分阶段侧载（Dropper）、Android 无障碍服务控屏接管与四态覆盖层钓鱼
* **活跃时间与地区**：2026 年 3 月 30 日 CERT Polska 披露 · 波兰（定向针对波兰本地商业银行用户） · 行动包含多个分别仿冒波兰主流银行品牌（SGB、Alior Bank、BNP Paribas 等）的系列样本分支
* **涉事软件与样本**：恶意家族 `FvncBot`；核心剖析样本为仿冒 SGB 银行的 `sgb.apk`（应用名 `Token U2F Mobilna Ochrona SGB`，包名 `com.junk.knock`，版本 `1.423.675-ibx`，SHA-256：`96b47838ba48b881f4b8e007c5b8c2963db516556865695848ee252571fe5893`），内嵌释放二阶段应用 `payload_grass.apk`（应用名 `Android V.28.11`，包名 `com.core.town`，无障碍服务伪装名 `System Update`，SHA-256：`b4708b853ff64530776e8179a748b7e9469eb88491bceaffe3bf16cfe366d75a`）及伪装图片载荷 `qkcCg.jpg`（解密释放最终核心 DEX，SHA-256：`56c28cda7650e6d9287b8c260594bc759f9f7b47cf74b27ad914de0a57b315c6`）；样本托管域名 `ruvofech.it[.]com`，后端控制域名 `jeliornic.it.com`（观测解析 IP `104.21.59.199`）并结合 Firebase Cloud Messaging（FCM）；核心滥用未知来源应用安装、无障碍服务与 `MediaProjection` 录屏权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒波兰商业银行侧载落地

* **行为序列与强迫交互**：
  1. 攻击者将系列诱饵 APK 托管于 `ruvofech.it[.]com`，每个变体均精准仿冒不同波兰银行的品牌标识（如 SGB、Alior Bank、BNP Paribas）作为前台伪装。
  2. 受害者侧载安装 SGB 变体后，应用在系统应用抽屉中呈现官方风格的绿色 SGB 徽标与「Token ...」名称，降低用户戒心。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用名称】**
> * `"Token U2F Mobilna Ochrona SGB"`（SGB 移动安全 U2F 令牌）

![阶段 1 实景（报告原图）：侧载安装后在 Android 应用列表中伪装为绿色 SGB 银行徽标与 Token 名称的诱饵应用](../../../../assets/report_screenshots/p1_perm/cert-pl-9c1fb2ea20_9e50f492.png)

#### 阶段 2：假借「Play Component」诱导开放未知来源并安装二阶段应用

* **行为序列与强迫交互**：
  1. 受害者点击启动假银行应用后，前台展示「Play Component Required」落地页并突出显示绿色「INSTALL COMPONENT」按钮，同时向后端上报首次启动事件。
  2. 点击安装按钮后，应用强制跳转至 Android 系统「Install unknown apps（安装未知应用）」权限页，并在底部弹出「Installation permission required」提示诱导用户打开授权开关。
  3. 获权后，运行时安装器从资源目录释放并引导用户安装伪装为系统版本号的二阶段应用 `Android V.28.11`（`com.core.town`），同时向远端追踪接口回传安装成功事件。
* **真实诱骗原话 / 界面文案**：

> **【外层诱饵应用引导界面与提示文案】**
> * `"Play Component Required"`（需要 Play 组件）
> * `"The Play Component ensures secure and stable application functionality. Installation will take just a few seconds."`（Play 组件可确保应用安全稳定运行，安装仅需数秒。）
> * `"Install Component"`（安装组件）
> * `"Installation permission required"`（需要安装权限）
> * `"Permission granted! Try again"`（权限已授予！请重试）

![阶段 2 实景（报告原图）：假冒 SGB 令牌启动后展示 Play Component Required 诱骗页并引导点击 INSTALL COMPONENT](../../../../assets/report_screenshots/p1_perm/cert-pl-9c1fb2ea20_88e2fc47.png)

![阶段 2 实景（报告原图）：跳转 Android 安装未知应用设置页并弹出 Installation permission required 底部提示诱导开启来源授权](../../../../assets/report_screenshots/p1_perm/cert-pl-9c1fb2ea20_f62fe911.png)

#### 阶段 3：深链交接诱导开启无障碍服务与「正常」界面安抚

* **行为序列与强迫交互**：
  1. 二阶段应用安装完成后，外层诱饵界面按钮切换为「Activate」；用户点击后，程序通过 `core://setup` 自定义深链跳转至 `com.core.town` 的 `Setup Required` 引导界面。
  2. 界面进一步引导用户进入系统设置，为伪装成「System Update」的服务开启 Android 无障碍权限。
  3. 无障碍服务一旦启用，外层诱饵通过跨应用查询感知授权状态，随即在前台显示「All Systems Operational」安抚画面以消除受害者怀疑，后台则静默完成植入体注册。
* **真实诱骗原话 / 界面文案**：

> **【二阶段激活、权限引导与安抚文案】**
> * `"Activate"`（激活）
> * `"Setup Required"`（需要配置）
> * `"System Update"` / `"System Component"`（系统更新 / 系统组件——无障碍服务及前台通知伪装名称）
> * `"All Systems Operational"`（所有系统运行正常）

#### 阶段 4：远端建连、实时控屏与四态覆盖层窃密盗刷

* **行为序列与强迫交互**：
  1. 植入体向 `jeliornic.it.com` 注册设备并换取每设备专属凭证，随后通过 FCM 推送指令、HTTP 轮询与 WebSocket 实时会话接受攻击者远程操控。
  2. 依托无障碍权限与按需申请的 `MediaProjection` 录屏能力，恶意程序持续采集屏幕 UI 树结构、截获包含密码字段在内的文本输入变更，并支持远程派发触控点击、滑动手势、剪贴板注入、打开指定应用及全局导航按键操作。
  3. 操作员可按需动态下发四类全屏覆盖层——URL 钓鱼页（`url`）、内嵌 HTML 钓鱼页（`html`）、全黑屏遮罩（`black`）及加载中动画（`loading`）——用于在捕获网银登录凭据或掩护后台自动化资金转移时阻断受害者视觉察觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层正文话术。

---

### 真实样本静态逆向与代码对抗特征

* **双包分离与多阶段动态加载架构**：外层银行诱饵（`com.junk.knock`）仅承担品牌伪装、转化漏斗埋点与释放器角色，运行期经由 `DexClassLoader` 从应用私有目录动态加载安装器模块，再释放伪装为系统组件的独立二阶段包（`com.core.town`）并通过深链 `core://setup` 与 `ContentProvider` 协同交接，降低单一包体的静态风险暴露。
* **配置混淆与隐写载荷解密**：安装器配置（目标包名、深链与追踪端点）采用 Base64 结合 XOR 编码隐藏；二阶段应用则在初始化阶段将伪装为图像资源的 `qkcCg.jpg` 通过反射与 RC4 类流变换解密为 ZIP 压缩包并动态加载其中的最终核心 `classes.dex`。
* **广域无障碍滥用与混合远控通道**：二阶段清单声明了覆盖全事件类型、支持读取窗口层级内容及派发手势的高危无障碍服务，并配合 `MediaProjection` 前台服务实现屏幕流采集；控制面采用「FCM 异步唤醒 + HTTP 凭据认证批处理 + WebSocket 二进制指令流」组合架构，其中覆盖层模块还会向 WebView 注入脚本以在软键盘弹出时保持凭据输入框可见，强化凭据收割与四态遮罩对抗效果。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analysis of FvncBot campaign - CERT Polska](https://cert.pl/en/posts/2026/03/fvncbot-analysis)
