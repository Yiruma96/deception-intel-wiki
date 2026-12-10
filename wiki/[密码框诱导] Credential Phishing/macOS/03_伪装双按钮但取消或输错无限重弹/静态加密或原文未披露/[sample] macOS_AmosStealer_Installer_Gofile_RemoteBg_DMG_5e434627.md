# [sample] macOS AmosStealer installer.dmg 滥用 gofile.io 远程加载伪装背景图实样

* **攻击类型**：凭据钓鱼（密码框诱导）· 伪装安装器 DMG 镜像从第三方网盘拉取诱导背景图并引导绕过 Gatekeeper 后触发假系统密码框窃密
* **活跃时间与地区**：2024-04-26 首次捕获（MalwareBazaar 归档样本）；未披露具体国家/地区与感染人数。
* **涉事软件与样本**：
  * 恶意家族：`AmosStealer` / `AMOS (AtomicStealer)`
  * 伪装安装包与内部构件：`installer.dmg`（磁盘实测压缩体积 `2,727,934` 字节 / 2.66 MB；UDIF `0x80000005` zlib 块解压总体积 `4,012,032` 字节 / 约 3.83 MiB）；卷内含 3 个 Mach-O 切片（`x86_64` ×2 + `arm64`），并残留 `Chrome`、`.1.dylib`、`com.apple.app`、`www.app` 痕迹
  * 签名与权限声明：三切片统一 ad-hoc 签名（`signing_id`: `setup-555549445952f5ed9e9c32c9bb245148f74802f0`），携带权限声明 `com.apple.application-identifier`，无有效 Apple 开发者证书
  * 外部资产链接：`hxxps://store15[.]gofile[.]io/download/af7e4757-06db-4dac-a1cf-48eeff30cb9f/backm[.]png`
  * 样本 SHA-256：`5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7`（关联归档记录引用哈希 `3c479f1612beed5ac8653926fb44bff76740bfd23f3726d9e7b1c5ba96469866`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_5e4346270c59_5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_5e4346270c59a09c.dmg`（归档留存路径：`corpus/samples/unpacked/5e4346270c59a09c/installer.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告引流与伪装安装镜像投递

* **行为序列与强迫交互**：
  1. 攻击者借助搜索引擎广告投放高仿热门软件（如 Loom 录屏工具等）的钓鱼下载站点，诱骗 macOS 用户点击下载伪装安装包 `installer.dmg`（2.66 MB）。
  2. 镜像内层可执行体使用 `setup-` 前缀的 ad-hoc 签名冒充官方安装引导程序，但未经过 Apple 公证，在默认安全策略下会触发 Gatekeeper 拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：远程拉取安装背景图与 Gatekeeper 绕过引导

* **行为序列与强迫交互**：
  1. 受害者双击挂载 `installer.dmg` 后，镜像配置了背景图显示标记（`has_bg_image=true`），但未在包内内置静态背景图，而是在解压流中嵌入外部免费网盘直链 `hxxps://store15[.]gofile[.]io/download/af7e4757-06db-4dac-a1cf-48eeff30cb9f/backm[.]png`，实现从云端动态拉取并拼装高仿真安装引导背景图，以此规避对 DMG 静态图片哈希的查杀。
  2. 安装界面配合 `Applications` 拖拽指引画面，诱导用户通过右键打开或「仍要打开」绕过 Gatekeeper 校验，启动内层 Mach-O 载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高仿系统授权框与递进报错重输索密

* **行为序列与强迫交互**：
  1. 内层 Mach-O 运行后，通过导入的 `_popen` 与 `_system` 接口执行 shell 链完成隔离属性清理与部署准备。
  2. 参照 AMOS 同家族行为序列，程序通过 `osascript` 在前台弹出高仿 macOS `SecurityAgent` / `System Preferences` 模态密码框；初态刻意保留「Cancel」与「OK」双按钮以降低戒心，点击取消会被拦截并重新弹窗。
  3. 结合同家族本地 `dscl . authonly` 校验逻辑，当用户留空或输入错误口令时，弹窗切换为 `Incorrect password. Please try again. (4/10)` 递进报错态，迫使受害者输入真实开机口令。
* **真实诱骗原话 / 界面文案**：

> **【同家族伪双按钮与报错重试参照界面文案】**
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（com.apple.audio.driver2 想要进行更改。输入您的密码以允许此操作。）
> * `"Incorrect password. Please try again. (4/10)"`（密码不正确。请重试。(4/10)）

![阶段 3 实景（同序列真实界面参照）：伪双按钮（Cancel / OK）高仿 macOS 系统授权弹窗初态，模拟系统驱动请求更改并诱导用户输入开机密码](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列真实界面参照）：经校验失败后切换至 Incorrect password. Please try again. (4/10) 递进报错重输提示框，迫使用户交出真实开机口令](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：浏览器凭据与系统钥匙串窃取

* **行为序列与强迫交互**：
  1. 依托已获取的系统密码与权限，在后台采集 Chrome 凭据目录、系统钥匙串及加密货币钱包数据并打包回传（注：本样本静态镜像结构已证实 `Chrome` 痕迹及 `_popen` / `_system` 执行能力；具体假密码框原文与 C2 回传地址未以明文保存在本地磁盘静态字节中，属同家族动态阶段行为）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UDIF 容器解压与远程资产托管**：`installer.dmg` 实测压缩体积 `2,727,934` 字节，UDIF 解包状态正常，数据块类型为 `0x80000005`（zlib 压缩）与 `0xffffffff`（终止块），解压卷总体积 `4,012,032` 字节（约 3.83 MiB）。卷内 `plists`、`scripts` 与商业证书字段均为空，仅保留 `has_bg_image=true` 及唯一外部网盘直链 `hxxps://store15[.]gofile[.]io/download/af7e4757-06db-4dac-a1cf-48eeff30cb9f/backm[.]png`，反映出黑产构建流水线采用第三方匿名网盘动态托管诱导背景图的供应链特征。
* **三切片 Mach-O 符号与签名指纹**：卷内包含 3 个 Mach-O 切片（`x86_64` ×2 + `arm64`），每切片符号数均为 161，显式导入 `[__ZNSt3__120__throw_system_errorEiPKc, _popen, _system]`；统一携带 ad-hoc 签名 `signing_id = "setup-555549445952f5ed9e9c32c9bb245148f74802f0"` 及权限声明 `["com.apple.application-identifier"]`。
* **静态边界说明**：静态分析可字节级证实 DMG 容器结构、3 个 Mach-O 切片、`setup-` 伪装签名、`gofile[.]io` 外部背景图直链以及 `_popen` / `_system` 命令调用能力；由于卷内脚本及明文字符串表为空，`osascript` 弹窗原文、本地 `dscl` 验密与具体回传 C2 均依据 AMOS 同家族行为序列补全。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为 MalwareBazaar 归档单包实样逆向分析档案；关联父级事件：`[事件] Google赞助商广告伪装Loom录屏工具官网投递AMOS变种弹窗窃取macOS钥匙串`）。
* **真实下载样本**：
  * [MalwareBazaar 样本页面（SHA-256: 5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7）](https://bazaar.abuse.ch/sample/5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7/)
  * 完整 SHA-256：`5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_5e4346270c59_5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_5e4346270c59a09c.dmg`
