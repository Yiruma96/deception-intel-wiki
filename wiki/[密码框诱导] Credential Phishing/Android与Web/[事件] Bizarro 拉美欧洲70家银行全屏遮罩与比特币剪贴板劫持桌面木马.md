# [事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马

* **攻击类型**：桌面银行木马（Banking Trojan）× 全屏系统安全更新伪造遮罩 × 双因素验证码（2FA）诱骗 × 手机端恶意应用二维码侧载诱导 × 比特币钱包剪贴板劫持
* **活跃时间与地区**：2021年5月由卡巴斯基 GReAT 披露（2021–2024 持续扩散） · 起源于巴西，扩展至南美（巴西、阿根廷、智利）及欧洲（西班牙、葡萄牙、法国、意大利、德国） · 瞄准欧洲及南美多国共 **70 家银行**客户，并与附属团伙或钱骡（money mules）协作完成资金变现转账
* **涉事软件与样本**：
  * 恶意家族：`Trojan-Banker.Win32.Bizarro` / `Trojan-Banker.Win64.Bizarro`（Windows 桌面木马，含 x64 模块）
  * 载荷组件：垃圾邮件投递 `.msi` 安装包 → 释放含恶意 Delphi DLL、合法 `AutoHotkey` 或 `AutoIt` 脚本执行器及调用导出函数的短脚本的 ZIP 压缩包
  * 本机驻留与伪装标识：`%userprofile%\<AutoIt或AutoHotKey执行器名>.jkl`（感染标记空文件）、`%userprofile%\bizarro.txt`（回连成功标记文件）、`%userprofile%` 目录下经多字节 XOR 加密存储的银行品牌 Logo JPEG 图片、工作目录下由 `vkbAlcvtlY` 指令释放的自删除 `.bat` 批处理脚本
  * 托管与外部服务：被入侵的 WordPress 站点、Amazon（AWS）与 Microsoft Azure 服务器（用于存放载荷压缩包与收集遥测数据）；Google Charts API（`http://chart.apis.google.com/chart`）用于动态生成 Android 恶意应用下载二维码
  * 参考 MD5 哈希（Securelist 披露的 10 个样本）：`e6c337d504b2d7d80d706899d964ab45`、`daf028ddae0edbd3d7946bb26cf05fbf`、`5184776f72962859b704f7cc370460ea`、`73472698fe41df730682977c8e751a3e`、`7a1ce2f8f714367f92a31da1519a3de3`、`0403d605e6418cbdf8e946736d1497ad`、`d6e4236aaade8c90366966d59e735568`、`a083d5ff976347f1cd5ba1d9e3a7a4b3`、`b0d0990beefa11c9a78c701e2aa46f87`、`38003677bfaa1c6729f7fa00da5c9109`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：垃圾邮件投递与双架构 MSI 安装包诱导下载

* **行为序列与强迫交互**：
  1. 攻击者批量发送包含恶意下载链接的垃圾邮件（spam emails），诱导目标用户点击链接下载并运行 `.msi` 安装程序。
  2. `.msi` 安装包内嵌两个下载链接，运行时依据受害者主机的处理器架构选择对应链接，从被入侵的 WordPress、Amazon（AWS）或 Azure 服务器拉取 ZIP 压缩包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借合法脚本引擎加载恶意 DLL 并强制重置网银会话

* **行为序列与强迫交互**：
  1. 解压 ZIP 后获得三部分组件：Delphi 编写的恶意 DLL、合法的 `AutoHotkey`（部分样本为 `AutoIt`）脚本执行器、以及用于调用恶意 DLL 导出函数的短脚本。
  2. 木马启动后立即终止主机上全部正在运行的浏览器进程，强制切断受害者已登录的网上银行会话，并禁用浏览器的自动填充（autocomplete）功能，迫使受害者重新打开浏览器并手动重新输入银行账号与密码。
  3. 收集系统环境信息（计算机名、操作系统版本、默认浏览器名称、已安装杀毒软件名称），使用存在拼写缺陷的 User-Agent 向遥测服务器发送 POST 请求，并在 `%userprofile%` 目录创建以脚本执行器命名的 `.jkl` 空文件作为感染标记。
  4. 加载 `magnification.dll` 并获取已废弃 API `MagSetImageScalingCallback` 的地址初始化屏幕捕获模块，同时持续枚举所有系统窗口名称（剔除空格、`ñ`/`á` 等重音字符及 `-` 等非字母符号）以匹配硬编码的 70 家目标银行清单。
  5. 一旦检测到目标网银窗口打开，后门立即执行 `ipconfig /flushdns` 清空本地 DNS 缓存（规避被封锁 IP），随后解析域名并绑定 C2 socket，连接成功后写入 `%userprofile%\bizarro.txt`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高仿银行界面全屏冻结遮罩与双因素验证码诱骗

* **行为序列与强迫交互**：
  1. Bizarro 核心后门内置超过 **100 条** C2 控制指令，其中绝大多数用于向受害者展示不同逼真程度的欺诈弹窗（从标准 Windows 消息框到带银行官方 Logo JPEG 的定制全屏界面）。
  2. 执行高级遮罩指令时，木马隐藏 Windows 任务栏、将桌面背景灰化并锁定全屏弹窗，期间受害者无法关闭窗口，也无法打开任务管理器（Task Manager）中断操作。
  3. 弹窗界面伪装为“系统遭受入侵需要立即更新”或“正在安装安全与浏览器性能组件”，并附带随时间推进的动态进度条以拖延时间；同时弹出伪造的错误提示框、智利国民身份/税务编号（RUT）确认框及系统重启提示框，诱导受害者重复提交网银凭据与双因素认证（2FA）动态验证码，并对后台发生的真实转账交易放松警惕。
* **真实诱骗原话 / 界面文案**：

> **【Windows 错误提示弹窗原话（`dkxqdpdv` 指令触发）】**
> * `"Los datos ingresados son incorrectos, por favor intente nuevamente."`（直译：「输入的数据有误，请重新尝试。」）
>
> **【原文转述话术（`vanessa`、`LMAimwc` 及全屏“安全更新”冻结遮罩话术）】**
> * 确认码诱骗框（`vanessa` 指令）：在弹窗中直接回显受害者此前输入的智利身份/税务编号 RUT（Rol Único Tributario）与具体数值以伪装合法业务流程，要求用户进一步输入确认信息或验证码。
> * 重启诱导框（`LMAimwc` 指令）：提示用户当前计算机必须重新启动，才能完成一项与系统安全相关的操作。
> * 全屏冻结与交易安抚话术：西语定制全屏界面告知受害者其系统已遭入侵（compromised）需紧急更新，或正在安装安全与浏览器性能增强组件；大多数此类弹窗还会明确安抚受害者，称在“安全更新”期间出现的任何账户交易均仅为验证客户身份所用，无需担心，以此诱导受害者配合批准攻击者发起的资金转账请求。

#### 阶段 4：手机系统探测与二维码诱导 Android 恶意应用侧载

* **行为序列与强迫交互**：
  1. 为进一步绕过移动端验证或扩展至移动网银端，Bizarro 弹出专用界面要求受害者选择其智能手机的操作系统类型。
  2. 若受害者选择 Android，C2 服务器向受控端下发恶意手机应用的下载链接；木马随即请求 Google Charts API 生成二维码图像，并在桌面端弹窗展示该二维码要求受害者使用手机扫码安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（移动端系统选择与扫码安装引导）】**
> * 先后弹窗要求受害者选择自己智能手机的操作系统类型，并在生成二维码后弹窗提示用户扫描屏幕上的二维码以获取并安装相应应用。

#### 阶段 5：键鼠远控劫持转账、比特币剪贴板替换与痕迹清理

* **行为序列与强迫交互**：
  1. 在全屏遮罩拖延时间及键盘记录（`COZUMEL` 启动 / `COZUMARIA` 停止）获取完整口令与 2FA 验证码的同时，攻击者通过远程鼠标移动与点击指令（`<|ztUjzwtR|>`、`<|SuaykRJ|>`、`<|SuaykJI|>`、`<|IXjzwtR|>`）及键盘输入劫持指令（`carmena`）直接操控受害者网银页面完成资金划转，再交由钱骡或附属人员套现。
  2. 与此同时，Bizarro 持续监控 Windows 系统剪贴板，一旦检测到受害者复制了比特币（Bitcoin）钱包地址，立即在后台静默将其替换为木马开发者控制的地址。
  3. 窃密与盗刷完成后，攻击者下发 `LkingWajuGhkzwu` 关闭后门，或通过 `vkbAlcvtlY` 指令在工作目录释放 `.bat` 批处理脚本将木马从磁盘彻底删除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **入口混淆与运行期代码还原**：
  * 恶意 Delphi DLL 的导出函数代码字节在静态状态下被保护器移除，仅在运行时由高度混淆的 DLL 入口函数动态恢复；入口函数大量采用常量展开（constant unfolding）与垃圾指令插入（junk code insertion）对抗静态分析。
  * 早期版本仅保护入口函数，后期新版进一步对导入 API 函数调用实施混淆保护。
* **隐蔽遥测与资源加密细节**：
  * 遥测 POST 请求硬编码了存在两处拼写错误的 User-Agent（`compatible;` 后缺少空格，且末尾缺少右括号 `)`），早期及后续版本均未修正：
    ```text
    Mozilla/4.0 (compatible;MSIE 6.0; Windows NT 5.0
    ```
  * 银行定制弹窗所需的品牌 Logo 与指引 JPEG 图像均以加密形式存放在 `%userprofile%` 目录，展示前在内存中通过多字节异或（multi-byte XOR）算法动态解密。
  * 屏幕捕获与剪贴板监控调用 `magnification.dll` 的未推荐（deprecated）API 函数 `MagSetImageScalingCallback`。
* **二维码动态生成请求格式**：
  ```text
  http://chart.apis.google.com/chart?chs=<QR code width>x<QR code height>&cht=qr&chld=<error correction level>&chl=<link to the application>
  ```
* **C2 核心指令集（100+ 指令代表性分组）**：
  * **状态与银行标识上报**：`<|PT|>`（上报 Bizarro 版本、OS、计算机名、唯一 ID、杀软及以 `leetspeak` 编码的当前命中银行代号）。
  * **文件操作**：`<|DownloadFile|>`、`<|UploadFile|>`、`<|Folder|>`、`<|File|>`（按掩码搜索或传输文件）。
  * **键鼠远控**：`<|SuaykRJ|>`（左键单击）、`<|SuaykJI|>`（左键双击）、`<|IXjzwtR|>`（右键单击）、`<|ztUjzwtR|>`（移动鼠标），格式为 `<|command name|>x coordinate<|>y coordinate<<|`；`carmena`（篡改用户键盘实际输入）。
  * **键盘记录与生命周期控制**：`COZUMEL`（开启键盘记录）、`COZUMARIA`（停止键盘记录）、`LkingWajuGhkzwu`（关闭后门）、`vkbAlcvtlY`（释放自删除 BAT 脚本）。
  * **社工弹窗触发**：`dkxqdpdv`（西语输入错误框）、`vanessa`（回显 RUT 号码的确认码输入框）、`LMAimwc`（要求重启完成安全操作提示框）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bizarro banking Trojan expands its attacks to Europe - Securelist](https://securelist.com/bizarro-banking-trojan-expands-its-attacks-to-europe/102258)
