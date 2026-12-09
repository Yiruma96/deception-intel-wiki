# [sample] macOS MacSync 2.03MB ZIP 容器冒充 Ledger Wallet 窃密实样（23026395）

* **攻击类型**：密码框诱导 · ZIP 容器投递与自绘假密码框 / 钱包凭据窃密
* **活跃时间与地区**：2026 年 4 月 23 日首次捕获（来源：MalwareBazaar，标签 `macsync, zip`）· 活跃地区未披露
* **涉事软件与样本**：恶意家族 `MacSync` · 冒充加密钱包客户端 `Ledger Wallet`（`CFBundleIdentifier`：`com.ledger.live`，`CFBundleDisplayName` / `CFBundleExecutable`：`Ledger Wallet`，`CFBundleShortVersionString`：`2.133.0`，版权声明 `2025 Ledger Wallet Team`，`LSUIElement`：`false`）· Electron 容器成员 `app.asar` + `Info.plist` · 归档文件 `2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip`（`2,030,023` 字节；原始情报记录交付文件名 `d6ee79d12ccb3b74179e0b70ea9a826eed12031146b789b0b7c60b8536d683df.zip`）· SHA-256 `2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e` · 样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync_2302639595cb_2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync_2302639595cb41ec.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ZIP 归档投递与钱包品牌冒充

* **行为序列与强迫交互**：
  1. 攻击者投递体积为 `2,030,023` 字节的 ZIP 压缩归档（规避针对 `.dmg` 镜像的常规监控，利用 macOS 原生归档实用工具双击自动解压降低用户操作摩擦）。
  2. 压缩包内通过明文 `Info.plist` 将自身伪装为合法加密钱包软件 `Ledger Wallet`（`com.ledger.live` v2.133.0），以前台可见应用壳形式（`LSUIElement=false`）诱导受害者运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：假系统与钱包校验密码框诱导

* **行为序列与强迫交互**：
  1. 依据同族动态行为参考，运行期解压 `app.asar` 内多层 `base64` 与 `gzip` 编码载荷后，在自绘框架或模拟系统模态窗中弹出仿系统设置或 `Ledger Live` 安全校验密码框。
  2. 界面剥离取消退出按键，通过循环重弹施压索取 macOS 开机登录密码、钱包口令及助记词（由于核心执行逻辑封装于未静态展开的 `app.asar` 内，静态层面未能直接提取逐字弹窗文案）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `app.asar` 载荷未经静态解包，无法直出逐字文案；同族参考行为表现为冒充 macOS 系统偏好设置或加密钱包安全校验界面，诱导用户输入系统开机密码或钱包凭据。
>
> **【同行为序列参考界面文案】**
> * `"Required Application Helper. Please enter password for continue."`（“需要应用辅助程序。请输入密码以继续。”）
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 2 实景（同序列真实界面参照）：System Preferences 灰色弹窗，左侧为橙色系统挂锁图标，提示 Required Application Helper. Please enter password for continue.，下方为空白密码输入框与单一蓝色 Continue 按钮，无 Cancel 取消键。](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

![阶段 2 实景（同序列单按钮变体参照）：灰色圆角系统模态框，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为 Password 输入框与单一 OK 按钮，同样缺少 Cancel 取消键。](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：钥匙串与浏览器钱包扩展窃密外传

* **行为序列与强迫交互**：
  1. 依据同族动态行为参考，获取凭据后通过 `osascript` / 系统命令访问 macOS 钥匙串并收集浏览器钱包扩展数据，打包外传。
  2. 本样本静态分析边界仅止于容器元数据，未发现明文 C2 地址与外传 URL。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 容器与残缺布局实测**：
  * 磁盘实样 `2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip` 体积 `2,030,023` 字节（ZIP 魔数 `504b0304`），解包仅包含 `app.asar` 与 `Info.plist` 两个成员。
  * `Info.plist` 声明了 `CFBundleExecutable`（`Ledger Wallet`）与图标配置，但归档内缺失顶层 Mach-O 可执行体（`macho=null`）与 `icon.icns`，属于非标准残缺 Electron `.app` 组件投递布局。
* **Info.plist 明文伪装字段**：
  ```xml
  CFBundleIdentifier: com.ledger.live
  CFBundleDisplayName: Ledger Wallet
  CFBundleShortVersionString: 2.133.0
  LSUIElement: false
  ```
* **静态分析边界说明**：`Info.plist` 内未检出任何 URL 或签名证书；全部执行逻辑藏于不透明归档 `app.asar` 之中，静态字节无法直接还原自绘密码框源码或确认 C2 端点。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本地单包实测独立剖析档案（关联专题：`wiki/[密码框诱导] Credential Phishing/[密码框诱导] Credential Phishing.md`，无外部独立网页报告 URL）
* **真实下载样本**：
  * MalwareBazaar 本地归档样本，完整 SHA-256：`2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync_2302639595cb_2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip`
  * 样本总库路径（解包载荷）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync_2302639595cb41ec.zip`
  * 本地解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2302639595cb41ec\2302639595cb41ec36598359599d85eff307864ff63fe9c7ef9c72bf3c00f96e.zip`
