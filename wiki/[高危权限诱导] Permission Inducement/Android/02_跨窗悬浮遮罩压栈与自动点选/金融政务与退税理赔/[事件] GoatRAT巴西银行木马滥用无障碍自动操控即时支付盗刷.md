# [事件] GoatRAT巴西银行木马滥用无障碍自动操控即时支付盗刷

* **攻击类型**：Android 银行木马（高仿银行安全模块侧载投毒 + 极简无障碍权限诱导 + 悬浮窗遮罩覆盖 + 基于无障碍的自动转账系统 ATS 劫持巴西即时支付 PIX）
* **活跃时间与地区**：2023 年 3 月（Cyble 披露针对巴西多家银行的 GoatRAT 新型 ATS 变种）至 2023 年 7 月（捕获面向 Android 13 的重型体积膨化实样 `1b38f612`） · 巴西（定向攻击 NuBank、Banco Inter、PagBank 等巴西主流数字银行用户）
* **涉事软件与样本**：
  * **伪装应用与名称**：`Módulo de Segurança`（巴西银行常见“安全模块”命名，APK 下载文件名 `apk20.apk`）、`teste app`（本地实样桌面应用名，图标实测伪装巴西联邦储蓄银行 `CAIXA`）
  * **包名与组件**：`com.goatmw`（Cyble 分析样本）；`com.tgt.mmt`（本地实样，无障碍服务类 `com.tgt.mmt.events.Accessibility`，后台组件 `Server`）
  * **签名证书**：`38661ea0b53f278f620a3f2c8db6da8ef8ca890e`（Cyble 多样本复用证书指纹）；伪造人名证书 `CN=Mr. Paxton Doyle PhD, OU=Production, O=Group, L=Dinamouth, ST=New Jersey, C=Syrian Arab Republic`（本地实样 `1b38f612`）
  * **恶意家族**：GoatRAT（早期为 Android 远控木马，2023 年变种演进为集成 ATS 自动转账框架的银行木马）
  * **投递短链与 C2**：短链 `hxxps://bit[.]ly/nubankmodulo` → 重定向至 `hxxps://goatrat[.]com/apks/apk20.apk`（`hxxps://goatrat[.]com` 同时作为管理面板）；PIX 收款密钥下发 C2：`hxxp://api.goatrat[.]com:3008`
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`POST_NOTIFICATIONS`（本地实样全包仅声明极简权限集，刻意不申请短信、通讯录、通话或设备管理器权限）
  * **靶标银行包名**：NUBank（`com.nu.production`）、Banco Inter（`br.com.intermedium`）、PagBank（`br.com.uol.ps.myaccount`）
  * **哈希与本地样本**：
    * Cyble 分析样本 `com.goatmw`：SHA-256 `6583a9b6b83738e0bf2a261fc04483e18772da3241e467fdef37a8e27b1869a7`、SHA-1 `60358f26853ccba6f137901c57147442e868041b`、MD5 `9a8e85cf1bbd32c71f0efa42ffedf1a0`
    * **本地实测在野样本** `com.tgt.mmt`（28,838,678 字节，`minSdk=24 → targetSdk=33`）：SHA-256 `1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoatRAT_1b38f612a6e8_1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031.zip` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoatRAT_1b38f612a6e83edb.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（短链伪装银行“安全模块”诱骗侧载）

* **行为序列与强迫交互**：
  1. 攻击者通过恶意短链 `hxxps://bit[.]ly/nubankmodulo`（伪装成巴西最大数字银行 Nubank 的官方安全模块升级入口）引流受害者，点击后重定向至 `hxxps://goatrat[.]com/apks/apk20.apk` 下载安装包。
  2. 安装包在桌面伪装为巴西银行常用安全组件名称 `Módulo de Segurança`（“安全模块”）；在同期捕获的 Android 13 变种 `com.tgt.mmt` 中，攻击者进一步使用 `CAIXA` 银行图标配合 `teste app` 名称，并将包体膨化至 28.8 MB 以规避部分 30 MB 体积上限的云端静态扫描器或沙箱。
* **真实诱骗原话 / 界面文案**：原文未披露引流短信或落地页具体正文，仅披露分发短链命名 `nubankmodulo` 及应用伪装名称 `"Módulo de Segurança"`（“安全模块”）。

---

#### 阶段 2：端内强迫弹窗与无障碍/悬浮窗授权诱导

* **行为序列与强迫交互**：
  1. 应用安装并启动后，立即在后台启动名为 `Server` 的服务连接 C2（`hxxp://api.goatrat[.]com:3008`）以提前拉取攻击者指定的收款 PIX 密钥与转账金额配置。
  2. 前台随即为受害者弹出无障碍与悬浮窗权限请求提示。在本地实样 `1b38f612a6e8` 的真机动态运行序列中，恶意应用在黑底界面弹出标题为 `ALERTA` 的葡语全屏提示框，**仅提供单一确认按钮 `ATIVAR`（“激活”）而无取消或拒绝按钮**，以“提供优化且包容的无障碍体验”为由诱导用户点击。
  3. 点击 `ATIVAR` 后，应用直接拉起 Android 系统「无障碍（Accessibility）」设置列表页，引导用户在「已下载的应用（DOWNLOADED APPS）」中找到伪装 `CAIXA` 银行图标的 `teste app`（或 `Módulo de Segurança`）并手动拨动开关开启无障碍服务及悬浮窗权限。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `1b38f612a6e8` 实拍葡语单按钮无障碍诱导弹窗】**
> * 弹窗标题：`"ALERTA"`（“警告”）
> * 弹窗正文：`"Gostaríamos de chamar sua atenção para a importância de ativar a permissão de acessibilidade em seu dispositivo. Essa funcionalidade é projetada para fornecer uma experiência otimizada e inclusiva para todos os usuários."`（“我们谨提请注意在您的设备上启用无障碍权限的重要性。此功能旨在为所有用户提供优化且具包容性的体验。”）
> * 唯一操作按钮：`"ATIVAR"`（“激活”）

![阶段 2 实景（本机实拍）：GoatRAT 本地实样 1b38f612a6e8 启动后弹出仅有唯一 ATIVAR 按钮的葡语无障碍诱导对话框](../../../../assets/samples/android/1b38f612a6e8_emu_step1.png)

![阶段 2 实景（本机实拍）：跳转至 Android 系统无障碍设置列表，已下载应用中可见伪装 CAIXA 图标的 teste app](../../../../assets/samples/android/1b38f612a6e8_emu_step2.png)

---

#### 阶段 3：目标银行识别与悬浮黑幕覆盖遮挡

* **行为序列与强迫交互**：
  1. 获取无障碍权限后，GoatRAT 持续监听窗口状态事件，比对当前前台活跃应用包名是否命中目标巴西银行清单：`br.com.intermedium`（Banco Inter）、`com.nu.production`（NUBank）或 `br.com.uol.ps.myaccount`（PagBank）。
  2. 一旦检测到受害者打开并登录上述目标银行 App，木马立即利用 `SYSTEM_ALERT_WINDOW` 权限在合法银行应用上方叠加一个伪造银行界面的悬浮覆盖层（Overlay Window），彻底遮挡受害者视线，掩盖后台正在进行的自动化转账操作。
* **真实诱骗原话 / 界面文案**：原文未披露覆盖层窗口内部具体提示文案。

---

#### 阶段 4：无障碍自动转账系统（ATS）操控 PIX 实时盗刷

* **行为序列与强迫交互**：
  1. **读取页面控件树节点**：GoatRAT 将当前银行应用界面的无障碍节点树存入可迭代集合，调用 `getText()` 遍历定位预设界面提示词，无需截获短信验证码或银行密码即可直接在已登录会话内操作。
  2. **自动填入攻击者 PIX 收款密钥**：以 Banco Inter（`br.com.intermedium`）的 ATS 逻辑为例，木马扫描屏幕上的关键字 `"CPF, CNPJ, celular, e-mail ou aleatória"`（“CPF、CNPJ、手机号、邮箱或随机密钥”，即 PIX 收款键输入框占位提示），匹配后调用 `getPIX()` 将从 C2 获取的攻击者 PIX 密钥自动填入输入框。
  3. **自动填入盗转金额**：接着扫描界面中的金额占位文本 `"0,00"`，定位金额字段并自动注入 `money` 变量中保存的转账金额。
  4. **自动点击确认完成划款与撤罩**：最后持续检索 `"Pagar"`（“支付”）与 `"CONFIRMAR"`（“确认”）按钮节点，调用 `performAction()` 模拟点击完成 PIX 即时转账。交易完成后立即调用移除悬浮窗代码撤掉覆盖层，令受害者难以察觉资金已被实时划走。
* **真实诱骗原话 / 界面文案**：原文未披露此阶段对受害者展示的欺诈文案（木马在覆盖层掩护下直接检索正版银行界面的葡语控件文本 `"CPF, CNPJ, celular, e-mail ou aleatória"`、`"0,00"`、`"Pagar"`、`"CONFIRMAR"` 执行静默点击）。

---

### 真实样本静态逆向与代码对抗特征

* **极简权限面与重型包体膨化双对抗**（本地实样 `1b38f612` 实测取证）：
  * 传统银行木马常申报 30–40 项敏感权限，而 `com.tgt.mmt` 全包未加壳（1 个 DEX 文件，3,434,272 字节）却将总体积膨化至 `28,838,678` 字节（逼近部分端云静态检测与沙箱的 30 MB 阈值），同时在 Manifest 中仅声明以 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`POST_NOTIFICATIONS` 为核心的极简权限集合，完全不申请 `READ_SMS`、`READ_CONTACTS`、`CALL_PHONE` 或 `BIND_DEVICE_ADMIN`，以此降低安装期静态告警。
  * 无障碍服务类 `com.tgt.mmt.events.Accessibility` 在配置中将 `accessibility_service_description` 直接敷衍填为应用名 `"teste app"`，并采用 Faker 风格的伪造签名证书（`C=Syrian Arab Republic`、`ST=New Jersey`）。
* **ATS 核心监控与自动化操控流程**（Cyble 逆向披露）：
  * **目标包名匹配**：监听无障碍事件比对 `com.nu.production`、`br.com.intermedium`、`br.com.uol.ps.myaccount`。
  * **控件遍历与注入**：通过无障碍节点集合 `getText()` 精准匹配巴西银行 PIX 转账流程的关键标签（`"CPF, CNPJ, celular, e-mail ou aleatória"`、`"0,00"`、`"Pagar"`、`"CONFIRMAR"`），配合 `getPIX()` 与 `performAction()` 实现全程无短信劫持的自动化端内资金盗转，并在交易结束后自动销毁悬浮覆盖窗。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cyble: GoatRAT Android Banking Trojan Targeting Brazilian Banks](https://cyble.com/blog/goatrat-android-banking-trojan-variant-targeting-brazilian-banks)
* **真实下载样本**：
  * MalwareBazaar（Android 13 重型极简权限实样 `com.tgt.mmt`）：SHA-256 `1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoatRAT_1b38f612a6e8_1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoatRAT_1b38f612a6e83edb.apk`
* [Zimperium: 2023 Mobile Banking Heists Report (PDF)](https://lp.zimperium.com/hubfs/MAPS_MTD/WP/FIN/2023_Mobile_Banking_Heists_Report.pdf)
