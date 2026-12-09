# [sample] macOS MacStealer-Cluster-c086（light.framework_light）假密码框与 Keychain 窃密样本（af776575）

* **攻击类型**：密码框诱导（Credential Phishing）· 非系统宿主伪造原生模态密码框 + Keychain/数据库凭据读取
* **活跃时间与地区**：原文及样本归档未披露具体活跃时间与地理分布（来自 MalwareBazaar 公开恶意样本库）
* **涉事软件与样本**：
  * **恶意家族**：`MacStealer-Cluster-c086`
  * **内层载荷名称**：`light.framework_light`（文件大小 `2,926,944` 字节；仿冒目标为 `System Preferences` / 应用更新助手）
  * **内层载荷 SHA-256**：`af776575806413078163d239194942e3a8c11e1aec2721e429f31c57cd2daf26`
  * **原始归档文件名**：`27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip`
  * **攻击面与触发组件**：macOS 桌面端 `.framework_light` 载体加载、非系统认证宿主弹出模态密码框、Keychain 与本地数据库查询接口
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c086_af7765758064_27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c086_af77657580641307.framework_light`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与投递

* **行为序列与强迫交互**：
  1. 攻击者将恶意 Mach-O 二进制载荷伪装封装在应用更新包或框架组件 `light.framework_light`（归档于 `27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip`）中向 macOS 用户投递。
  2. 受害者下载并解压该组件包至本地环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导运行与框架加载

* **行为序列与强迫交互**：
  1. 受害者双击运行或通过宿主程序侧载启动 `light.framework_light`。
  2. 二进制代码初始化后激活凭据窃取逻辑，并在前台构造仿冒系统提示的模态交互界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与假密码框凭据诱导

* **行为序列与强迫交互**：
  1. 非系统认证宿主进程弹出仿冒 `System Preferences` / 应用更新助手样式的原生模态密码框（控件树文本完整可读，窗口视觉上采用系统挂锁图标伪装）。
  2. 弹窗采用无取消按钮的单按钮阻断设计（仅保留 `Continue` 或 `OK` 确认键，剥离 `Cancel` 取消退路），迫使受害者在密码框内输入 macOS 登录密码。
  3. 当用户输入错误口令或对话框超时时，恶意程序以 `0ms` 延迟原位重弹同款单按钮索密弹窗（结合 `dscl . -authonly` 等方式校验口令有效性），持续阻塞用户操作直至取得真实开机密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹窗标题冒充 `System Preferences` / 应用更新助手，提示用户输入 macOS 登录密码以继续。
>
> **【同序列参考弹窗界面文案（源自本机实测参照截图）】**
> * 标题栏：`"System Preferences"`（系统偏好设置）
> * 提示语 1：`"Required Application Helper. Please enter password for continue."`（需要应用助手。请输入密码以继续。）
> * 按钮 1：`"Continue"`（继续，无取消按钮）
> * 提示语 2（单 `OK` 变体）：`"System Preferences wants to make changes. Type your password to allow this."`（系统偏好设置想要进行更改。键入您的密码以允许此操作。）
> * 输入框占位符与按钮 2：`"Password"` / `"OK"`（密码 / 好）

![阶段 3 实景（本机实拍 · 同行为序列真实参照）：剥离取消键的单按钮 System Preferences 假密码框，附橙色系统挂锁、Required Application Helper. Please enter password for continue. 提示语与单一蓝色 Continue 按钮](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

![阶段 3 实景（本机实拍 · 单按钮变体真实参照）：无取消退路的单 OK 模态密码框，提示 System Preferences wants to make changes. Type your password to allow this. 迫使用户交出管理员开机口令](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：口令窃取与 Keychain/本地数据库读取

* **行为序列与强迫交互**：
  1. 恶意程序捕获受害者提交的 macOS 登录口令后，进一步调用内嵌的钥匙串查询与数据库操作方法（二进制内含 `getKeychainQuery:`、`passwordPASSWORDpassword` 及系列 `executeUpdate:` 方法）。
  2. 攻击者结合获取的开机密码与本地查询能力，读取系统钥匙串及应用数据库中的敏感凭据完成收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制实测提取字符串与 Objective-C 方法锚点**（提取自 `light.framework_light`，`2,926,944` 字节）：
  * 桩辅助段与口令相关字符串：
    * `__stub_helper`
    * `password`（多处）
    * `passwordPASSWORDpassword`
  * Keychain 查询与配置/命令更新方法选择器：
    * `getKeychainQuery:`
    * `updateTable:`
    * `updateCommandStatus:s:`
    * `UpdateDormantConfig:`
  * SQLite / FMDB 风格数据库更新与绑定执行方法：
    * `executeUpdate:error:withArgumentsInArray:orDictionary:orVAList:`
    * `executeUpdate:withArgumentsInArray:`
    * `executeUpdate:`
    * `executeUpdate:values:error:`
    * `executeUpdate:withParameterDictionary:`
    * `executeUpdate:withVAList:`
    * `executeUpdateWithFormat:`
    * `executeUpdate:withErrorAndBindings:`
    * `update:withErrorAndBindings:`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地 MalwareBazaar 实样独立分析档案）。
* **真实下载样本**：
  * 家族归类：`MacStealer-Cluster-c086`（MalwareBazaar 来源样本）
  * 内层载荷 SHA-256：`af776575806413078163d239194942e3a8c11e1aec2721e429f31c57cd2daf26`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c086_af7765758064_27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c086_af77657580641307.framework_light`
  * 本地核验落盘路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\extra_27d982e7d5dddebf\inner2\light.framework_light`（归档 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip`）
