# [sample] macOS PyStealer 68.23 MiB LZFSE（bvxn）压缩膨胀 DMG 伪装金融安全传输诱导全盘访问实样

* **攻击类型**：高危权限诱导 · 伪装安全文件传输应用绕过 Gatekeeper 与诱导授予 macOS 完全磁盘访问权限（Full Disk Access / TCC 受保护目录）窃密
* **活跃时间与地区**：2023-06-01 首次捕获 / 归档（Objective-See 恶意样本库） · 全球范围（macOS 桌面端） · 单一 DMG 镜像体积 `69,870,628` 字节（约 68.23 MiB / 69.87 MB）
* **涉事软件与样本**：
  * **恶意家族**：`PyStealer`
  * **伪装载体与品牌标识**：`PyStealer_Empire_Transfer_12.3.23.dmg`（内嵌 `EMPIRE · Secure File Transfer` 品牌标识与加密传输图标）
  * **压缩与封装格式**：Apple 专有 `bvxn`（LZFSE）压缩 UDIF DMG 磁盘映像（文件头魔数 `6276786e00020000`），无有效 Apple Developer ID 公证签名
  * **高危权限目标**：绕过 Gatekeeper 侧载拦截；诱导获取 macOS TCC 受保护目录（Desktop/Documents/钥匙串）与完全磁盘访问权（Full Disk Access）
  * **主载荷 SHA-256**：`a7cdc1565197a7bc7bfc5c14ab2de4db3617007681faf93661b950dc0bf3a2b5`
  * **归档包 SHA-256**：`42e2d49c091548623661a484c8c39ebe871ae8b51cc0be87a43977aaf6808850`（`PyStealer.zip`）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/PyStealer_a7cdc1565197_PyStealer.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/PyStealer_a7cdc1565197a7bc.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：超大体积 LZFSE 压缩 DMG 投递与 Gatekeeper 右键绕过诱导

* **行为序列与强迫交互**：
  1. 攻击者以金融转账、安全文件传输（`EMPIRE · Secure File Transfer`）或大型破解效率工具名义投递 `PyStealer_Empire_Transfer_12.3.23.dmg`（`69,870,628` 字节），利用近 70 MB 的庞大体量绕过多数云沙箱与邮件网关 32–50 MB 的文件扫描体积上限。
  2. 因镜像内嵌未公证载荷且无有效 Apple Developer ID 签名，直接双击会触发 macOS Gatekeeper 拦截；镜像在挂载窗口背景图中放置大字图文指示与指向图标的左向箭头，手把手教唆受害者「右键点击文件 → 选择 Open」，并在后续弹出的任何安全确认框中点击 `Ok` / `Yes`，诱导用户手动突破首道系统防线。
* **真实诱骗原话 / 界面文案**：

> **【DMG 挂载背景图诱骗文案（本样本实提画面）】**
> * `"EMPIRE"`
> * `"Secure File Transfer"`（安全文件传输）
> * `"Right Click File Then Click Open"`（右键点击文件，然后点击打开）
> * `"Click Ok/ Yes on any following popups to securely open the document!"`（在随后出现的任何弹窗上点击 Ok / Yes 以安全打开文档！）

![阶段 1 实景（本机实拍 · 本 SHA-256 样本实提）：`a7cdc1565197` 实样内嵌 DMG 背景图，白色界面顶部印有「EMPIRE」与圆形纹章图标及「Secure File Transfer」字样，中央左向箭头配合大字指示「Right Click File Then Click Open」及「Click Ok/ Yes on any following popups to securely open the document!」](../../../../assets/samples/macos/a7cdc1565197_dmg_background.png)

#### 阶段 2：借「完成设置 / 系统辅助」诱导授予完全磁盘访问或目录访问权

* **行为序列与强迫交互**：
  1. 用户按引导绕过 Gatekeeper 完成运行或拖拽安装后，`PyStealer` 家族常见诱导链会以「需要访问文件以完成安装/设置」或借助脚本宿主（如 Script Editor / Terminal）跳板索取高危文件访问能力。
  2. 恶意应用不采用单文件选择器（File Picker），而是引导用户在 macOS TCC 权限弹窗或「隐私与安全性 → 完全磁盘访问（Full Disk Access）」面板中授予宽泛目录读取权限，为批量扫描用户敏感文件铺路。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 首次启动或运行期间以「需要访问文件以完成安装/设置」为由，引导用户放行脚本宿主或在系统设置中勾选完全磁盘访问（注：具体运行期弹窗文案因 DMG 内层采用 `bvxn` 压缩加密/未静态解出，此处为 `PyStealer` 同家族行为特征）。

![阶段 2 实景（本机实拍 · 同行为序列参照）：网页或本地引导调起 Script Editor 提示框（「Do you want to allow this website to open "Script Editor"?」），引导用户放行脚本宿主执行命令](../../../../assets/samples/macos/ref_lab_jamf_reclaim_disk_fda_lure.png)

![阶段 2 权限授权实景（本机实拍 · 同行为序列参照）：macOS TCC 文件夹访问授权弹窗（以「"TextMate" would like to access files in your Desktop folder.」为例，含 Don't Allow 与 Allow 按钮）](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 3：启动内嵌 Python 运行时批量收割凭据与钱包资产

* **行为序列与强迫交互**：
  1. 获得用户目录或全盘读取权限后，约 68.23 MiB 镜像内封装的完整 Python / PyInstaller 运行时与依赖库开始在后台执行窃密脚本。
  2. 依照 `PyStealer` 家族既定逻辑，脚本遍历并收集浏览器 Cookie 与登录凭据（Chrome / Firefox）、macOS 钥匙串（`~/Library/Keychains`）以及加密货币钱包文件，并打包回传攻击者控制端（注：本样本静态解包受阻，C2 域名与内层命令未从静态字节直接析出）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple `bvxn`（LZFSE）专有压缩与体量对抗**：
  * 磁盘实测文件大小为 `69,870,628` 字节（约 68.23 MiB / 69.87 MB），与 `48 KB` 级别的迷你窃密 DMG 形成逾 `1,400` 倍体量跨度。
  * 文件头魔数为 `6276786e00020000`（ASCII 标识 `bvxn`，即 Apple LZFSE 压缩块），尾部附带标准 `koly` UDIF 尾表及 Protective MBR / Primary GPT 分区结构。
* **静态解压器盲区实证**：
  * 仅支持传统 zlib 压缩块的常规 DMG 静态解析器面对该样本时直接报错 `unsupported_compression`（错误码 `0x2`、`0x80000007`、`0xffffffff`），解压输出字节数为 `0`，`fs_info`、`Info.plist`、内层 `.app` 及 `Mach-O` 列表均返回为空；必须挂载支持 Apple LZFSE（`bvxn`）的专用解码器或在运行期动态监控其对敏感路径的访问。
* **静态分析边界说明**：
  * DMG 容器大小、SHA-256、`bvxn` 魔数及背景图 `a7cdc1565197_dmg_background.png` 均为本地实样直接提取实证；由于 `bvxn` 内层文件系统未由常规 zlib 工具静态展开，Python/PyInstaller 运行时细节、TCC 全盘访问引导步骤与浏览器/钥匙串/钱包窃密外传链路依据 `PyStealer` 家族公开档案与同序列行为归纳。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地归档恶意实样深度静态逆向分析档案，无独立外部网页报告。
* **真实下载样本**：
  * **主载荷 SHA-256**：`a7cdc1565197a7bc7bfc5c14ab2de4db3617007681faf93661b950dc0bf3a2b5`
  * **归档包 SHA-256**：`42e2d49c091548623661a484c8c39ebe871ae8b51cc0be87a43977aaf6808850`（来源池：`ObjectiveSee_Local`）
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/PyStealer_a7cdc1565197_PyStealer.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/PyStealer_a7cdc1565197a7bc.dmg`
  * **本地解包与原始归档路径**：
    * [PyStealer_Empire_Transfer_12.3.23.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a7cdc1565197a7bc/PyStealer_Empire_Transfer_12.3.23.dmg)（`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a7cdc1565197a7bc\PyStealer_Empire_Transfer_12.3.23.dmg`）
    * [PyStealer.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/PyStealer.zip)（`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\PyStealer.zip`，解压密码 `infect3d`）
