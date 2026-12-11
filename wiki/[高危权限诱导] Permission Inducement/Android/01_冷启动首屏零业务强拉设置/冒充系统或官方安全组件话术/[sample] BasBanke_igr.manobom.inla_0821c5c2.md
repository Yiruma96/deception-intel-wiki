# [sample] BasBanke 零读屏能力位借 TTS 语音播报、伪造 Google Informa 提示及假省电 32% 遮罩窃取巴西网银凭据逆向分析（igr.manobom.inla / 0821c5c2）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（假冒 Instagram 访客查看诱饵 + TTS 语音引导 + 伪造系统 Toast + 1 秒定时器重拉 + 假省电 32% 遮罩掩护银行覆盖层窃密）
* **活跃时间与地区**：2019 年 · 巴西（拉丁美洲地区；对应 GBHackers 2019 巴西银行木马披露及 MalRadar 样本编号 `MR_066`，归属事件参见同目录 `[事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据.md`）
* **涉事软件与样本**：伪装应用名 `Quem te visitou`（配 Instagram 风格图标 `icone_instaaaa.jpg`，布局内另残留上一轮改包标题 `"Outback Cupom"`） · 包名 `igr.manobom.inla` · 目标 SDK `26` · 恶意家族 `BasBanke` · 无障碍服务类名 `.execucoes`（配置文件 `res/xml-v13/teste2.xml`） · 静态能力位 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`（保留全局通配监听，未限定 `packageNames`） · Manifest 声明 34 项权限（含 `SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CAMERA`、`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`） · DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`MediaProjection` · 含 1 个未加壳 DEX（共 `2,190,348` 字节） · SHA-256 `0821c5c27d1ada3dcd1f57ebfee52cfeccec2857ef1ed73a04da40c40ec3acfe` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BasBanke_0821c5c27d1ada3d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交窥私单按钮强制入口

* **行为序列与强迫交互**：
  1. 样本以“查看谁偷偷访问了你的 Instagram 主页”为社交好奇心诱饵吸引用户安装，应用桌面显示为 `Quem te visitou` 并使用模仿 Instagram 的渐变视觉图标（`icone_instaaaa.jpg`）。
  2. 冷启动后 `igr.manobom.inla.main#_activity_create` 加载 `assets/pismaim.bal` 布局，首屏展示宣传卡片与智能算法文案，不提供任何取消、跳过或功能浏览入口，仅在底部设置唯一绿色主按钮 `ATIVAR RECURSO`（激活功能）。
* **真实诱骗原话 / 界面文案**：

> **【主界面宣传卡片与唯一按钮（巴西葡萄牙语，`assets/pismaim.bal` 与真机实采）】**
> * `"QUEM TE VISITOU NO Instagram / SEJA BEM-VINDO! / DESCUBRA QUEM VISITOU SEU PERFIL COM NOSSO ALGORITMO INTELIGENTE"`（直译：“谁在 Instagram 上访问了你 / 欢迎！/ 用我们的智能算法发现谁访问了你的个人主页”）
> * `"ATIVAR RECURSO"`（直译：“激活功能”）

![阶段 1 实景（本样本实采真机画面）：伪装为 Instagram 访客查询工具 `Quem te visitou`，首页仅呈现诱饵宣传图与唯一绿色主按钮 `ATIVAR RECURSO`](../../../../assets/samples/android/0821c5c27d1a_raw_frame.png)

#### 阶段 2：无取消出口的绿字富文本路径指引框

* **行为序列与强迫交互**：
  1. 用户点击 `ATIVAR RECURSO`（或触发 `main#_label2_click`）后，应用调用 `main#_vvvvvvvvvvvvvvvvv3()`，通过 `Common.Msgbox` 与 `CSBuilder` 弹出白色对话弹窗。
  2. 弹窗未提供取消出口，以醒目绿色居中富文本明示系统三级设置路径（其中服务名称由远端变量 `starter._vvv1` 动态控制），要求用户前往无障碍设置开启 `Quem te visitou`。
* **真实诱骗原话 / 界面文案**：

> **【绿字富文本路径弹窗（巴西葡萄牙语，`main#_vvvvvvvvvvvvvvvvv3` 与真机弹窗实测）】**
> * `"Caso você tenha dificuldades pode procurar nosso suporte oficial para auxiliar / Configurações > Acessibilidade > Quem te visitou"`（直译：“如果您遇到困难，可以联系我们的官方支持团队协助 / 设置 > 无障碍 > Quem te visitou”；代码模板中服务名占位为 `<recurso>`）

#### 阶段 3：伪造 `Google Informa` Toast、TTS 语音播报与 1 秒定时死循环

* **行为序列与强迫交互**：
  1. 应用通过 `ACTION_ACCESSIBILITY_SETTINGS` 跳转系统无障碍设置列表页的同时，一方面弹出冒充 Google 官方系统通知前缀的 `Google Informa:` Toast，另一方面调用 Android 系统 TTS（文本转语音）引擎直接口头念出操作指引，从视觉与听觉双通道降低用户戒心。
  2. 在系统无障碍服务详情页中，`Quem te visitou` 引用 `strings.xml#descricao_brasil1` 与服务描述自称“官方应用、全网可用”，宣称需要权限以运行所谓算法；随后系统弹出完全控制授权确认框 `"Allow Quem te visitou to have full control of your device?"`（`Allow` / `Deny`）。
  3. 若用户未开启即返回或在系统弹窗点击 `Deny` 拒绝授权，应用 `onResume` 与 1 秒高频 `Timer` 在返回后 2 秒与 10.5 秒仍持续重弹同一葡萄牙语设置指引框，拒绝降级为普通页面（真机拒权结果：`RELAUNCHED_LURE_DIALOG`）。
* **真实诱骗原话 / 界面文案**：

> **【冒充 Google 官方系统提示 Toast（巴西葡萄牙语）】**
> * `"Google Informa:"`（直译：“Google 通知：”，同步叠加 TTS 语音播报引导操作）
>
> **【系统无障碍服务详情页描述（巴西葡萄牙语，`strings.xml#descricao_brasil1` 与真机实采）】**
> * `"Aplicativo oficial / Funcional em toda nossa rede"`（直译：“官方应用 / 在我们整个网络中均可使用”）
> * `"Quem te visitou / Ativando o recurso você tem ativação do componente. * Funcional em toda nossa rede * Em caso de duvidas procure nosso suporte * Aplicativo oficial * Precisamos da permissão para que o algoritmo seja realizado"`（直译：“Quem te visitou / 激活该功能即可启用组件。* 在我们整个网络中均可使用 * 如有疑问请联系我们的支持团队 * 官方应用 * 我们需要该权限以使算法得以执行”）

![阶段 3 实景（本样本实采真机 9 帧 UTG 流转图）：记录点击 `ATIVAR RECURSO` 后弹出绿字设置路径框、跳转系统无障碍列表展示 `Quem te visitou`、服务详情页宣称“官方应用”、触发系统完全控制警告框并点击 `Deny` 后于 2 秒与 10.5 秒持续重弹诱导框的完整过程](../../../../assets/samples/android/0821c5c27d1a_utg_storyboard.png)

#### 阶段 4：假“省电 32%”遮罩掩护银行覆盖层窃密与撤权拦截

* **行为序列与强迫交互**：
  1. 获权瞬间，为安抚受害者并掩盖后台恶意行为，应用先弹出伪造的系统电池省电优化提示遮罩，声称实现 32% 电量节省。
  2. 虽然该样本刻意将无障碍配置文件中的 `canRetrieveWindowContent` 与 `canPerformGestures` 全部置为 `False`，但保留了全局通配窗口事件监听。一旦监测到巴西各大网银 App 切至前台，`.execucoes` 服务立即联动 `SYSTEM_ALERT_WINDOW` 权限弹出高仿网银登录覆盖层窃取账户与密码凭据。
  3. 当受害者察觉异常试图进入系统设置撤销无障碍权限时，服务主动触发 `GLOBAL_ACTION_HOME` 或 `GLOBAL_ACTION_BACK` 将用户弹回拦截撤权。
* **真实诱骗原话 / 界面文案**：

> **【获权后伪造系统省电遮罩（巴西葡萄牙语）】**
> * `"Economia de Energia / Bateria ... 32% de economia"`（直译：“节能 / 电池……节省 32%”）

---

### 真实样本静态逆向与代码对抗特征

* **B4A 明文架构与改包痕迹**：全包基于 B4A 开发且未加壳（1 个未加壳 DEX，共 `2,190,348` 字节），布局文件与字符串明文可读；除当前 `Quem te visitou` 伪装外，布局资源内仍残留上一轮钓鱼改包时的 `"Outback Cupom"` 优惠券字样。
* **“零读屏能力位”规避特征**：
  * `.execucoes`（`res/xml-v13/teste2.xml`）将 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False` 全部置为否，以规避仅依赖 `canRetrieveWindowContent=True` 判定高危木马的静态规则；但保留全局通配监听（未限制 `packageNames`），结合 `SYSTEM_ALERT_WINDOW` 即可在检测到金融应用切至前台时叠加钓鱼覆盖层。
* **跨模态与高频重跳代码锚点**：
  * `igr.manobom.inla.main#_activity_create` 加载 `assets/pismaim.bal`
  * `main#_label2_click` → `main#_vvvvvvvvvvvvvvvvv3()`（`Common.Msgbox` + `CSBuilder` 绿字居中路径提示）
  * 结合 `ACTION_ACCESSIBILITY_SETTINGS` 跳转、`TextToSpeech`（TTS 语音播报）、`Toast`（`"Google Informa:"`）及 `onResume` + 1 秒 `Timer` 循环拉起
* **Manifest 与 DEX 高敏能力命中**：
  * `AndroidManifest.xml` 声明 34 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CAMERA`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`MediaProjection`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立网页报告（本篇为基于本地实样静态逆向与真机动态 UTG 复现的单包实证档案；对应公开样本编号 MalRadar `MR_066`，归属事件参见同目录 `[事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据.md`）。
* **真实下载样本**：
  * SHA-256：`0821c5c27d1ada3dcd1f57ebfee52cfeccec2857ef1ed73a04da40c40ec3acfe`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BasBanke_0821c5c27d1ada3d.apk`
  * 原始样本与 UTG 取证路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\basbanke__0821c5c27d.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\basbanke__0821c5c27d`
