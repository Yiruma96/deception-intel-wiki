# [sample] BasBanke 伪装 CleanDroid 清理工具与七大巴西银行覆盖页面样本（facb9c5a）

* **攻击类型**：密码框诱导 · Android 银行木马按需无障碍诱导与原生七银行覆盖层窃密（BasBanke 家族）
* **活跃时间与地区**：2019（MalRadar 2014–2021 样本池） · 巴西（全套葡萄牙语诱骗话术与 7 家巴西银行页面） · 单个实测未加壳 APK 样本（体积 `3,357,907` 字节，含 1 个 DEX `2,305,884` 字节，`AndroidManifest.xml` 声明 34 项权限）。
* **涉事软件与样本**：恶意家族 `basbanke`；伪装应用与桌面名称 `CleanDroid`（手机清理/优化工具外壳）；包名 `coyzin.lasterm.malanko`；无障碍服务列表回落名 `CleanDroid`（引用说明字符串 `descricao_brasil1`）；内置仿冒银行 Activity `bb`、`itaunormal`、`bradescoxim`、`santinha`、`santa_empresarial`、`brasilia1`、`loginuniversalmaster`（覆盖 Itaú、Bradesco、Santander、Banco do Brasil、Caixa 等 7 家巴西银行，全部 Activity 标签均伪装为 `CleanDroid`）；高危权限与组件 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；SHA-256 `facb9c5af7061422e2edebcdf39384a6da7dc3d67a85052672982a7002b2c79a`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/basbanke_facb9c5af7061422.apk`（原样本路径 `无障碍权限诱导攻击/datasets/android/样本库/恶意样本/basbanke__facb9c5af7.apk`，真机 UTG 目录 `basbanke__facb9c5af7`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：清理工具外壳伪装与按需触发潜伏

* **行为序列与强迫交互**：
  1. 样本以清理优化工具 `CleanDroid` 名义诱导安装，主入口在清单中设置 `android:excludeFromRecents=true` 以隐藏最近任务列表痕迹。
  2. 为规避自动化动态分析，应用在冷启动 0 秒时不直接索取任何系统权限，主界面仅展示一个绿色激活按钮 `ATIVAR`，待用户主动点击后才按需触发无障碍授权引导链路。
* **真实诱骗原话 / 界面文案**：

> **【主界面核心交互按钮文案（真机实采）】**
> * `"ATIVAR"`（激活）

![阶段 1 实景（真机实采原图）：CleanDroid 主界面全屏留白且仅展示绿色 ATIVAR 按钮，冷启动不直接弹权限窗以规避静态与沙箱扫描](../../assets/samples/android/facb9c5af706_raw_frame.png)

#### 阶段 2：原生图文引导弹窗强跳与空泛服务说明伪装

* **行为序列与强迫交互**：
  1. 用户点击 `ATIVAR` 后，应用立即弹出不可取消的原生教程弹窗，以「遇到困难可联系客服协助」的话术引导前往 `Configurações > Acessibilidade > CleanDroid`，点击 `OK` 后强制跳转至系统无障碍列表页。
  2. 在系统无障碍服务详情页中，由于样本未单独设置 `android:label`，列表直接回落显示伪装应用名 `CleanDroid`，其说明文案则以「网络官方应用」「运行必需权限」等空泛陈述掩盖真实的银行覆盖与跨应用点击能力。
* **真实诱骗原话 / 界面文案**：

> **【原生诱导教程弹窗原话（真机 UTG 实采）】**
> * `"Caso você esteja em dificuldades pode procurar nosso suporte para auxiliar.\n\nConfigurações > Acessibilidade > CleanDroid"`（如果您遇到困难，可以联系我们的客服协助。设置 > 无障碍 > CleanDroid）
>
> **【系统无障碍详情页说明原话（真机 UTG 实采）】**
> * `"CleanDroid\nAtivando o recurso você tem ativação do seu recurso.\n* Em caso de duvidas procure nosso suporte\n* Aplicativo oficial da rede\n* Precisamos da permissão para o funcionamento do aplicativo."`（CleanDroid：启用该功能即可激活您的功能。* 如有疑问请联系我们的客服 * 网络官方应用 * 我们需要该权限以保证应用正常运行。）

![阶段 2–3 实景（真机 UTG 9 帧全链路流转图）：依次展示 ATIVAR 首屏、葡萄牙语引导弹窗、系统 Accessibility 列表中的 CleanDroid 条目、服务详情页说明文案、Allow CleanDroid to have full control of your device? 系统高危弹窗，以及点击 Deny 拒权返回 +2.0s 和 +10.5s 后再度重弹的同一引导弹窗](../../assets/samples/android/facb9c5af706_utg_storyboard.png)

#### 阶段 3：拒权返回死循环重弹与完全控制权劫持

* **行为序列与强迫交互**：
  1. 当用户进入 `CleanDroid` 无障碍开关页尝试开启 `Use CleanDroid` 时，系统弹出完全控制权高危确认窗 `Allow CleanDroid to have full control of your device?`（提供 `Allow` 与 `Deny` 选项）。
  2. 真机 UTG 实测显示，一旦用户点击 `Deny` 拒绝授权并返回应用，主界面分别在 +2.0 秒与 +10.5 秒处持续重新弹出同一不可取消的葡萄牙语教程弹窗，仅提供 `OK` 跳转入口直至用户屈服授权。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍高危授权提示（真机 UTG 实采）】**
> * `"Allow CleanDroid to have full control of your device?"`（允许 CleanDroid 完全控制您的设备吗？）

#### 阶段 4：防卸载反撤权与七大巴西银行覆盖层窃密

* **行为序列与强迫交互**：
  1. 取得无障碍权限后，恶意服务立即接管界面交互，对系统设置页实施防卸载与防撤权操作阻断，防止用户关闭服务或卸载应用。
  2. 当后台监测到目标巴西银行应用切换至前台时，木马瞬时压栈弹出内置的 7 家巴西银行原生仿冒界面（包括 `itaunormal`、`bradescoxim`、`santinha`、`santa_empresarial`、`brasilia1`、`bb`、`loginuniversalmaster`，对应 Itaú、Bradesco、Santander、Banco do Brasil、Caixa 等银行）窃取网银登录凭据。
  3. 同步结合 `MediaProjection` 屏幕捕获、`READ_SMS` / `RECEIVE_SMS` / `SEND_SMS` 短信收发拦截与 `READ_CONTACTS` 权限完成验证码截获与资金盗刷收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体银行覆盖页内文字话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳 APK 与组件声明**：APK 体积 `3,357,907` 字节，内部包含 1 个未加壳标准 DEX（`2,305,884` 字节），`AndroidManifest.xml` 明文声明 34 项权限。
* **Activity 统一标签与身份混淆**：全部 7 个内置巴西银行仿冒页面（`bb`、`itaunormal`、`bradescoxim`、`santinha`、`santa_empresarial`、`brasilia1`、`loginuniversalmaster`）的 `android:label` 均被统一设为 `CleanDroid` 以掩盖银行界面语义；主入口配置 `android:excludeFromRecents=true` 隐藏任务视图；无障碍服务省略 `android:label` 以直接复用应用名 `CleanDroid`。
* **敏感 API 与权限组合**：DEX 与清单明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本篇基于 MalRadar 样本库实测真机 UTG 复现记录与静态字节取证整理）。
* **真实下载样本**：
  * `basbanke` 在野 APK 样本｜SHA-256：`facb9c5af7061422e2edebcdf39384a6da7dc3d67a85052672982a7002b2c79a`｜本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/basbanke_facb9c5af7061422.apk`（原样本库路径 `无障碍权限诱导攻击/datasets/android/样本库/恶意样本/basbanke__facb9c5af7.apk`，真机 UTG 实测目录 `basbanke__facb9c5af7`）。
