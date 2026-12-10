# [sample] BasBanke 假冒 Outback 餐券折扣结合 TTS 语音播报与伪造 Google Informa 提示循环诱开无障碍逆向分析（camilo.whienal.coyzim / 4ed7fdf5）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（假冒餐饮优惠券诱饵 + TTS 语音口播诱导 + 伪造系统 Toast + 1 秒定时器死循环强拉无障碍权限）
* **活跃时间与地区**：2019 年 · 巴西（拉丁美洲地区；属 BasBanke 银行木马家族单包实测样本，归属事件参见同目录 `[事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据.md`）
* **涉事软件与样本**：伪装应用名 `Férias Decolar`（服务详情页冒充 `Ticket Outback` 巴西澳拜客餐饮优惠券） · 包名 `camilo.whienal.coyzim` · 恶意家族 `BasBanke` · 无障碍服务类名 `.execucoes` · 静态能力位 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`（全局通配监听，未限定 `packageNames`） · Manifest 声明 34 项权限（含 `CAMERA`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）· DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`MediaProjection` · 文件大小 `3,357,909` 字节（含 1 个未加壳 DEX，共 `2,305,648` 字节） · SHA-256 `4ed7fdf504ddbff09f9ebe80856beb2dfdcaa18b43086317cec3017e11446a1a` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BasBanke_4ed7fdf504ddbff0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：极简主界面单按钮强制入口

* **行为序列与强迫交互**：
  1. 恶意应用桌面名称伪装为巴西旅游/度假品牌 `Férias Decolar`，启动主界面 `main` 后无任何功能浏览、跳过或取消入口，整个空白屏幕仅在底部放置一枚深绿色单按钮 `ATIVAR`（激活），迫使用户点击触发权限诱导流程。
* **真实诱骗原话 / 界面文案**：

> **【主界面唯一行动按钮（巴西葡萄牙语）】**
> * `"ATIVAR"`（直译：“激活”）

![阶段 1 实景（本样本实采真机画面）：应用主界面仅在底部展示一枚绿色 `ATIVAR` 按钮，无任何取消、跳过或正常业务功能入口](../../../../assets/samples/android/4ed7fdf504dd_raw_frame.png)

#### 阶段 2：不可取消图文路径弹窗诱导

* **行为序列与强迫交互**：
  1. 用户点击 `ATIVAR` 后，`main` 界面立即弹出白色对话框，以绿色居中字体告知用户需要激活资源/功能，并给出三级系统无障碍设置路径，引导用户前往系统设置开启 `Férias Decolar` 无障碍服务，弹窗仅保留确认出口（真机 UTG 实测节点流转共 `5` 节点 / `7` 边）。
* **真实诱骗原话 / 界面文案**：

> **【应用内诱导弹窗原文（巴西葡萄牙语，源码与真机弹窗实测）】**
> * `"VOCÊ PRECISA ATIVAR O RECURSO PARA UTILIZAR O PLUGIN / Configurações > Acessibilidade > Férias Decolar"`（直译：“您必须激活该功能才能使用插件 / 设置 > 无障碍 > Férias Decolar”）
> * `"Caso você esteja com dificuldades pode procurar nosso suporte para auxiliar. Configurações > Acessibilidade > Férias Decolar"`（直译：“如果您遇到困难，可以联系我们的支持团队协助。设置 > 无障碍 > Férias Decolar”）

#### 阶段 3：伪造 `Google Informa` Toast、TTS 语音口播与 1 秒定时器循环强拉

* **行为序列与强迫交互**：
  1. 应用跳转至系统无障碍设置列表页（`DOWNLOADED APPS` 下展示 `Férias Decolar` 开关，初始为 `Off`）的同时，在后台调用系统 TTS（文本转语音）播报引导语音，并在屏幕叠加伪造 Google 官方通知前缀的 `Google Informa:` Toast 提示，从视觉与听觉双通道教唆用户打开开关。
  2. 用户点进 `Férias Decolar` 无障碍服务详情页后，底部服务说明冒充 `Ticket Outback` 澳拜客官方应用，声称激活后每周可领多张 20 至 190 雷亚尔折扣券，并谎称需要权限以防止优惠券被其他客户盗用；随后系统弹出高危授权确认框 `"Allow Férias Decolar to have full control of your device?"`（列明可读取屏幕内容并代为操作，`Allow` / `Deny`）。
  3. 真机实测点击 `Deny` 拒绝授权并返回应用后，应用通过 `main#_activity_resume` 与 1000ms 定时器（`starter#_timer1_tick`）在 2 秒内及 10.5 秒后持续自动重弹同一葡萄牙语设置路径弹窗，拒绝进入任何正常功能页，形成强迫授权死循环（真机拒权结果：`RELAUNCHED_LURE_DIALOG`）。
* **真实诱骗原话 / 界面文案**：

> **【伪造 Google 官方提示 Toast（巴西葡萄牙语）】**
> * `"Google Informa: Ative a permissão para Férias Decolar"`（直译：“Google 通知：请为 Férias Decolar 启用权限”）
>
> **【无障碍服务详情页冒充 Ticket Outback 诱骗说明（巴西葡萄牙语）】**
> * `"Ticket Outback / Ativando o recurso você tem ativação do seu ticket. * Varios ticket por semana * Descontos de 20R$ até 190R$ * Em caso de duvidas procure nosso suporte * Aplicativo oficial da rede Outback * Precisamos da permissão para evitar que seu ticket seja usado por outros clientes"`（直译：“Ticket Outback / 激活该功能即可启用您的票券。* 每周多张票券 * 20 雷亚尔至 190 雷亚尔折扣 * 如有疑问请联系我们的支持团队 * Outback 连锁官方应用 * 我们需要该权限以防止您的票券被其他客户使用”）

![阶段 3 实景（本样本实采真机 9 帧 UTG 流转图）：记录点击 `ATIVAR` 弹出葡萄牙语设置路径指引、跳转系统无障碍列表、展示 `Ticket Outback` 优惠券诱骗说明、触发系统完全控制警告框并点击 `Deny` 后，于 2 秒及 10.5 秒内反复重弹诱导弹窗的完整闭环](../../../../assets/samples/android/4ed7fdf504dd_utg_storyboard.png)

#### 阶段 4：规避静态读屏能力位后的全局窗口监听与高危信息窃取

* **行为序列与强迫交互**：
  1. 该样本在无障碍配置中刻意将 `canRetrieveWindowContent`、`canPerformGestures` 与 `isAccessibilityTool` 全部设为 `False`，仅声明基础的全局通配无障碍监听（未限定 `packageNames`），结合 `SYSTEM_ALERT_WINDOW` 悬浮窗权限、`WRITE_SETTINGS`、`CAMERA` 以及通讯录/短信/屏幕录制相关能力（`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`MediaProjection`）实现进一步窃密与控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **逆向环境与样本可见性**：未加壳标准 APK（B4A 架构，含 1 个未加壳 DEX，共 `2,305,648` 字节），Manifest 权限与关键组件、字符串明文可读。
* **关键代码锚点**：
  * 定时器与消息诱导入口：`camilo.whienal.coyzim.starter#_timer1_tick`、`camilo.whienal.coyzim.starter#_xmenssagem_a`
  * 权限引导异步状态机：`ResumableSub_xSubirManoAPermissao#resume`
  * 返回后循环重拉入口：`main#_activity_resume`
* **无障碍能力位规避特征**：
  * 无障碍服务 `.execucoes` 静态配置 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围未限定 `packageNames`（全局通配）。
* **Manifest 与 DEX 高敏能力命中**：
  * `AndroidManifest.xml` 共声明 34 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CAMERA`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；DEX 明文引用 `AccessibilityNodeInfo`、`AccessibilityService`、`MediaProjection`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立网页报告（本篇为基于本地实样静态逆向与真机动态 UTG 复现的单包实证档案；归属事件参见同目录 `[事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据.md`）。
* **真实下载样本**：
  * SHA-256：`4ed7fdf504ddbff09f9ebe80856beb2dfdcaa18b43086317cec3017e11446a1a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BasBanke_4ed7fdf504ddbff0.apk`
  * 原始样本与 UTG 取证路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\basbanke__4ed7fdf504.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\basbanke__4ed7fdf504`
