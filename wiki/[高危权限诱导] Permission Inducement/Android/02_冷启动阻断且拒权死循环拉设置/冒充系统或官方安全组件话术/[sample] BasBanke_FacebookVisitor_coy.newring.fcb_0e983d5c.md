# [sample] BasBanke 伪装 Facebook 访客查看器以假 Google 提示与 1 秒循环重拉诱开无障碍样本剖析（0e983d5c）

* **攻击类型**：高危权限诱导（Android 无障碍服务滥用 + 社媒访客查看社工诱饵 + 伪造 Google 系统 Toast + 1 秒定时器拒权死循环）
* **活跃时间与地区**：2019 年 · 巴西（葡萄牙语界面与社工话术，针对巴西网银用户）
* **涉事软件与样本**：
  * **恶意家族**：`BasBanke`（归属母事件：`[事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据`）
  * **伪装应用**：`Quem viu teu perfil`（仿冒 Facebook 个人主页访客查看器）
  * **应用包名与开发框架**：`coy.newring.fcb`（基于 Basic4Android / B4A 框架开发）
  * **核心代码组件**：`coy.newring.fcb.main#_imageview2_click`、`coy.newring.fcb.main#_activity_resume`、`starter$ResumableSub_xSubirManoAPermissao#resume`、`starter#_xmenssagem_a`
  * **无障碍服务配置**：服务类 `.execucoes`（列表显示名 `Quem viu teu perfil`）；静态能力位刻意声明为 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围为全局通配（未限定 `packageNames`）
  * **高危权限与敏感 API**：`AndroidManifest.xml` 共声明 34 项权限（核心显性诱权共现包括 `CAMERA`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`，并含 `BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）；DEX 明文命中 `AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`
  * **样本哈希与体积**：SHA-256 `0e983d5cac17d44e1739695e894d8774170efbcf7dc11302c2a2a71ae64e1c6a`；APK 总计 `1,702,462` 字节（未加壳标准 APK，含 1 个明文 DEX 共 `2,188,832` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BasBanke_0e983d5cac17d44e.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒“谁看过你的 Facebook 主页”高转化诱饵引流

* **行为序列与强迫交互**：
  1. 攻击者将巴西银行木马伪装成 Facebook 访客查看工具 `Quem viu teu perfil`（包名 `coy.newring.fcb`）诱导受害者下载安装。
  2. 打开应用后，主屏幕顶部显示标题 `"QUEM TE VISITOU"`，中央放置仿 Facebook 蓝色徽标与放大镜人物图标，中间灰色卡片宣称借助“智能算法”可揭示谁访问过个人主页，底部提供仿 Facebook 风格的蓝色入口按钮 `"Entrar pelo Facebook"`，诱导受害者点击登录。
* **真实诱骗原话 / 界面文案**：

> **【主诱导页诱饵文案（真机实采）】**
> * 顶部标题：`"QUEM TE VISITOU"`（谁访问了你）
> * 卡片正文：`"Seja bem vindo !! / Descubra quem visitou seu perfil com nosso algoritimo inteligente."`（欢迎！！用我们的智能算法发现谁访问了您的个人资料。）
> * 入口按钮：`"Entrar pelo Facebook"`（通过 Facebook 登录）

![阶段 1 实景（本机实拍）：主页面以 "QUEM TE VISITOU" 为标题，展示仿 Facebook 徽标放大镜图标、"Descubra quem visitou seu perfil com nosso algoritimo inteligente." 文案与 "Entrar pelo Facebook" 按钮](../../../../assets/samples/android/0e983d5cac17_raw_frame.png)

#### 阶段 2：点击入口触发不可取消假“Facebook 激活”模态框

* **行为序列与强迫交互**：
  1. 用户点击入口图标或按钮（触发 `coy.newring.fcb.main#_imageview2_click`）后，应用并未跳转到任何真实的 Facebook 登录页面，而是直接在当前页面上方弹出不可取消的白色模态指引窗。
  2. 弹窗宣称必须启用特定功能才能查看主页访客，并用绿色字体给出精确到层级的系统设置路径 `"Configurações > Acessibilidade > Quem viu teu perfil"`，迫使受害者点击确认前往系统无障碍设置。
* **真实诱骗原话 / 界面文案**：

> **【假“Facebook 激活”模态弹窗文案（代码与真机实采）】**
> * 代码内嵌激活提示：`"FACEBOOK ATIVAÇÃO / VOCÊ PRECISA ATIVAR O RECURSO PARA VER VISITANTES NO SEU PERFIL"`（Facebook 激活 / 您需要启用此功能才能查看个人资料访客）
> * 真机实采指引路径：`"Caso você tenha dificuldades, basta procurar o nome do aplicativo na próxima janela / Configurações > Acessibilidade > Quem viu teu perfil"`（如遇困难，只需在下一窗口查找应用名称 / 设置 > 无障碍 > Quem viu teu perfil）

#### 阶段 3：跳转系统设置叠加伪造 `Google Informa` Toast 并自称官方应用

* **行为序列与强迫交互**：
  1. 应用跳转进入系统无障碍设置列表（`Accessibility`），在 `DOWNLOADED APPS` 中呈现 `Quem viu teu perfil (Off)`。
  2. 与此同时，后台方法 `starter#_xmenssagem_a` 在系统界面上叠加弹出伪造的 `"Google Informa: Ative a permissão para..."` Toast 提示，假冒 Google 官方系统消息催促用户立即开启权限。
  3. 进入 `Quem viu teu perfil` 服务详情页后，服务描述文本以列表形式列举查看访客等功能点，并公然自称为「网络官方应用」（`"Aplicativo oficial da rede"`），诱导用户在系统随后弹出的完全控制警告框（`Allow Quem viu teu perfil to have full control of your device?`）中点击 `Allow`。
* **真实诱骗原话 / 界面文案**：

> **【伪造 Google 官方提示 Toast 文案】**
> * `"Google Informa: Ative a permissão para"`（Google 通知：请激活权限以……）
>
> **【无障碍服务详情页伪装自述（真机实采）】**
> * `"Quem viu teu perfil / Ativando o recurso você tem ativação do componente. / * Veja quem visitou seu perfil / * Fique atento a novas visitas / * Em caso de duvidas procure nosso suporte / * Aplicativo oficial da rede / * Precisamos da permissão para localizar os visitantes"`（启用该功能即可激活组件。* 查看谁访问了您的个人资料 * 随时关注新访问 * 如有疑问请联系我们的支持团队 * 网络官方应用 * 我们需要权限来定位访客）

#### 阶段 4：`onResume` 与 1 秒定时器拒权死循环重拉及后续银行窃密

* **行为序列与强迫交互**：
  1. 在真机动态测试中，当用户在系统高危控制权限弹窗点击 `Deny` 拒绝授权并返回后，`coy.newring.fcb.main#_activity_resume` 与 `starter$ResumableSub_xSubirManoAPermissao#resume` 协同 **1 秒 `Timer` 轮询**，在返回后 `+2.0s` 立即重弹同一 `"Configurações > Acessibilidade > Quem viu teu perfil"` 诱导模态框（底部附带 `OK` 按钮），并在 `+10.5s` 持续锁死在该引导弹窗，反复施压逼迫用户屈服授权。
  2. 一旦获得无障碍控制，木马随即结合 `SYSTEM_ALERT_WINDOW`、`MediaProjection`、`CAMERA`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS` 与 `WRITE_SETTINGS` 等高危权限，实施巴西网银凭据覆盖窃取与短信拦截。
* **真实诱骗原话 / 界面文案**：

> **【拒权重拉界面复现文案】**
> * 模态框重复锁定：`"Caso você tenha dificuldades, basta procurar o nome do aplicativo na próxima janela / Configurações > Acessibilidade > Quem viu teu perfil"`（确认按钮：`"OK"`）

![阶段 4 实景（本机实拍 UTG 9 帧全链路流转图）：完整记录从 QUEM TE VISITOU 入口页、激活指引弹窗、系统 Accessibility 列表（Quem viu teu perfil Off）、服务详情 "Aplicativo oficial da rede" 自述、系统完全控制警告点击 Deny，直至 +2.0s 与 +10.5s 立即重弹激活指引弹窗的 1 秒循环施压](../../../../assets/samples/android/0e983d5cac17_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳 B4A 编译结构**：经本地 ZIP/AXML/DEX 静态核验，本样本为未加壳标准 APK（总计 `1,702,462` 字节），包含 1 个明文 DEX（`2,188,832` 字节），无商用加壳特征，基于 Basic4Android（B4A）框架构建。
* **双 `False` 静态无障碍能力位伪装**：
  * 无障碍服务 `.execucoes` 在静态配置中将 `canRetrieveWindowContent`、`canPerformGestures` 与 `isAccessibilityTool` 均设为 `False`，且显性高敏权限共现突出表现为 `CAMERA`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 三项，以此掩盖其真实银行木马监听意图；但监听范围仍为全局通配（未限定 `packageNames`）。
* **关键代码与权限锚点**：
  * 诱导弹窗与 1 秒重拉循环锚点：`coy.newring.fcb.main#_imageview2_click`、`coy.newring.fcb.main#_activity_resume`、`starter$ResumableSub_xSubirManoAPermissao#resume`、伪造 Google Toast 方法 `starter#_xmenssagem_a`。
  * `AndroidManifest.xml` 共声明 34 项权限，高敏权限与 DEX API 命中 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CAMERA`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`AccessibilityService`、`AccessibilityNodeInfo`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页来源（本档案基于本地捕获在野 APK 样本的静态字节取证与真机 UTG 动态实测生成；关联母事件见 `[事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据`）
* **真实下载样本**：
  * 完整 SHA-256：`0e983d5cac17d44e1739695e894d8774170efbcf7dc11302c2a2a71ae64e1c6a`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BasBanke_0e983d5cac17d44e.apk`
  * 本地原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\basbanke__0e983d5cac.apk`
  * 本地真机 UTG 实测目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\basbanke__0e983d5cac`
