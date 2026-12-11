# [sample] BasBanke 伪装 Max Cupons 优惠券与多行返利广告淹没无障碍说明样本（aed37f5c）

* **攻击类型**：密码框诱导 · Android 银行木马多行营销话术淹没无障碍说明与覆盖层窃密（BasBanke 家族）
* **活跃时间与地区**：2019（MalRadar 2014–2021 样本池） · 巴西（葡萄牙语及巴西雷亚尔 `R$` 返利文案） · 单个实测未加壳 APK 样本（体积 `1,681,843` 字节，含 1 个 DEX `2,191,644` 字节，`AndroidManifest.xml` 声明 34 项权限）。
* **涉事软件与样本**：恶意家族 `basbanke`；伪装应用与桌面名称 `Max Cupons`（宣称 `"Aplicativo oficial da rede Max Cupons"` 的优惠券/票券返利应用）；包名 `pine.coyzinhu.infee`；首页远程请求地址 `http://80.82.67.246/MaxCupons/`；无障碍配置文件 `res/xml/teste2`（列表回落服务名 `Max Cupons`）；高危权限与组件 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；SHA-256 `aed37f5c9ac97d0ed484a2b3cd23b04c943326d2ffe6472b0e01e03bc616844a`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/basbanke_aed37f5c9ac97d0e.apk`（原样本路径 `无障碍权限诱导攻击/datasets/android/样本库/恶意样本/basbanke__aed37f5c9a.apk`，真机 UTG 目录 `basbanke__aed37f5c9a`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：返利优惠券外壳伪装与按需触发按钮

* **行为序列与强迫交互**：
  1. 样本伪装为优惠券返利应用 `Max Cupons!!`，启动后首页通过 WebView 尝试加载远端地址 `http://80.82.67.246/MaxCupons/`（离线环境下显示 `Webpage not available / net::ERR_INTERNET_DISCONNECTED`），底部固定放置绿色激活按钮 `Ativar Cupom!!`。
  2. 应用在冷启动时并不立即请求无障碍权限，仅当受害者主动点击 `Ativar Cupom!!` 后才按需激活后续诱导弹窗，以此规避自动化沙箱冷启动检测。
* **真实诱骗原话 / 界面文案**：

> **【主界面标题与激活按钮文案（真机实采）】**
> * `"Max Cupons!!"`（Max 优惠券！！）
> * `"Ativar Cupom!!"`（激活优惠券！！）

![阶段 1 实景（真机实采原图）：Max Cupons!! 首页加载 http://80.82.67.246/MaxCupons/（断网显示 Webpage not available），底部呈现绿色 Ativar Cupom!! 按需触发按钮](../../../../assets/samples/android/aed37f5c9ac9_raw_frame.png)

#### 阶段 2：不可取消引导弹窗与「营销广告长文稀释」无障碍说明

* **行为序列与强迫交互**：
  1. 点击 `Ativar Cupom!!` 后，应用弹出不可取消的原生 `Msgbox`，以「需激活权限以验证门票并防止优惠券被其他客户共享」为借口，引导用户进入 `Configurações > Acessibilidade > Max Cupons`（并声称在门店时可请工作人员协助开启），点击 `OK` 后强跳系统无障碍列表页。
  2. 在系统无障碍服务详情页中，恶意配置 `res/xml/teste2` 通过「每周多张票券」「20 雷亚尔至 190 雷亚尔折扣」「官方支持」「防他人盗用票券」等多行返利广告条目淹没真实权限诉求，削弱用户对完全控制设备风险的警觉。
* **真实诱骗原话 / 界面文案**：

> **【原生诱导教程弹窗原话（真机 UTG 实采）】**
> * `"Caso você esteja em um estabelecimento você pode procurar um de nossos funcionários para auxiliar.\n\nConfigurações > Acessibilidade > Max Cupons"`（如果您正在门店内，可以请我们的工作人员协助。设置 > 无障碍 > Max Cupons）
>
> **【系统无障碍详情页多行营销稀释文案（真机 UTG 实采）】**
> * `"Max Cupons\nAtivando o recurso você tem ativação do seu ticket.\n* Varios ticket por semana\n* Descontos de 20R$ até 190R$\n* Em caso de duvidas procure nosso suporte\n* Aplicativo oficial da rede Max Cupons\n* Precisamos da permissão para evitar que seu ticket seja usado por outros clientes"`（Max Cupons：启用该功能即可激活您的票券。* 每周多张票券 * 20 雷亚尔至 190 雷亚尔折扣 * 如有疑问请联系我们的客服 * Max Cupons 网络官方应用 * 我们需要该权限以防止您的票券被其他客户使用）

![阶段 2–3 实景（真机 UTG 9 帧全链路流转图）：依次展示 Max Cupons!! 首页、葡萄牙语引导弹窗、系统 Accessibility 列表中的 Max Cupons 条目、多行返利广告淹没的服务详情页、Allow Max Cupons to have full control of your device? 系统高危弹窗，以及点击 Deny 拒权返回 +2.0s 和 +10.5s 后再度重弹的同一 OK 引导弹窗](../../../../assets/samples/android/aed37f5c9ac9_utg_storyboard.png)

#### 阶段 3：`onResume` 拒权死循环重弹重跳

* **行为序列与强迫交互**：
  1. 在系统无障碍开关页点击开启 `Use Max Cupons` 时，系统弹出 `Allow Max Cupons to have full control of your device?` 高危确认弹窗。
  2. 一旦用户点击 `Deny` 拒绝授权并返回应用，程序在 `onResume` 回调中检测授权状态标记，并在 +2.0 秒与 +10.5 秒处无休止重弹同一不可取消的葡萄牙语 `OK` 引导弹窗，且不提供取消或退出通道，迫使用户返回设置完成授权。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍高危授权提示（真机 UTG 实采）】**
> * `"Allow Max Cupons to have full control of your device?"`（允许 Max Cupons 完全控制您的设备吗？）

#### 阶段 4：目标应用切前台 WebView 登录覆盖与二阶段卡密核验（同序列参照）

* **行为序列与强迫交互**：
  1. 取得无障碍权限后，木马在后台持续监听前台窗口切换并在目标银行或支付应用切前台时压栈渲染高仿 WebView 覆盖层表单，骗取账号密码后可进一步串联卡号/CVV 核验页，并配合短信读取与屏幕录制权限完成盗刷。
  2. 注：以下两张图像为同序列移动覆盖层木马的真实运行界面参照（分别实采自 `Chameleon` 样本 `b8ea74902684` 的 `Hey, Login Now` WebView 登录表单，以及样本 `51f9c37c3eec` 的 `Enter card details` 二阶段卡密填写页），用于完整还原此类覆盖层的界面形态。
* **真实诱骗原话 / 界面文案**：

> **【同序列通用 WebView 登录与卡密覆盖层界面文案（参照截图实景）】**
> * 登录表单参照：`"Hey, Login Now"` / `"Employee ID"` / `"Next"` / `"Forgot password?"`（嘿，立即登录 / 员工 ID / 下一步 / 忘记密码？）
> * 卡密核验参照：`"Enter card details"` / `"Card number"` / `"Continue"`（输入银行卡详情 / 卡号 / 继续）

![阶段 4 实景 A（同序列通用 WebView 登录覆盖层参照 · 实采自 Chameleon 样本 b8ea74902684）：全屏 WebView 呈现 Hey, Login Now 标题、Employee ID 输入框、Next 按钮与 Forgot password? 链接的凭据收集表单](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景 B（同序列二阶段卡密核验 WebView 覆盖层参照 · 实采自样本 51f9c37c3eec）：白底网页显示 Enter card details 标题、多种卡组织图标、Card number 输入框与蓝色 Continue 按钮](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳 APK 与组件声明**：APK 体积 `1,681,843` 字节，内部包含 1 个未加壳标准 DEX（`2,191,644` 字节），`AndroidManifest.xml` 明文声明 34 项权限。
* **字节数组运行时解密与配置混淆**：所有诱导提示文案均以字节数组存储并在运行期通过 `BA.__b` 解密还原，静态字节层面无法直接明文检出引导语；无障碍配置 `res/xml/teste2` 仅声明 `android:description` 而省略 `android:label`，使系统设置列表自动回落显示品牌名 `Max Cupons`，同时多 Activity 统一标题标签以隐藏真实意图。
* **敏感 API 与权限组合**：DEX 与清单明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本篇基于 MalRadar 样本库实测真机 UTG 复现记录与静态字节取证整理）。
* **真实下载样本**：
  * `basbanke` 在野 APK 样本｜SHA-256：`aed37f5c9ac97d0ed484a2b3cd23b04c943326d2ffe6472b0e01e03bc616844a`｜本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/basbanke_aed37f5c9ac97d0e.apk`（原样本库路径 `无障碍权限诱导攻击/datasets/android/样本库/恶意样本/basbanke__aed37f5c9a.apk`，真机 UTG 实测目录 `basbanke__aed37f5c9a`）。
