# [事件] FrigidStealer借被黑网站假冒浏览器更新定向投递macOS窃密木马

* **攻击类型**：密码框诱导 / 假冒软件更新诱导下载与系统权限密码框窃密（被黑站点 Web Inject + TDS 分流 + macOS Gatekeeper 旁路 + `osascript` 假系统口令弹窗）
* **活跃时间与地区**：2025-01 上旬至 2025-02（关联 TA2726 TDS 基础设施至少自 2022-09 起活跃，FrigidStealer C2 `askforupdate[.]org` 首次观测于 2024-12-12，Safari/Chrome 主题 macOS 样本首次捕获于 2025-01-19 / 2025-01-20，Proofpoint 于 2025-02-18 披露） · 面向北美以外地区的企业与个人 macOS 用户（Intel 与 Apple Silicon 架构；同期同一 TDS 在北美向 TA569 SocGholish 分流，在法国、英国等欧洲地区向 Windows 用户投递 DOILoader/Lumma Stealer/DeerStealer，向 Android 用户投递 Marcher 银行木马） · 具体感染总数原文未披露
* **涉事软件与样本**：伪装应用为 Google Chrome 与 Safari 浏览器更新器（`Google Chrome` / `Safari Updater`）；关联威胁组织为 TA2726（TDS 流量分发）与 TA2727（载荷投递）；恶意家族为 FrigidStealer（Go 语言编写、Wails 框架构建并采用 ad-hoc 自签名的 Mach-O 可执行文件，封装于 `.dmg` 磁盘映像）；TDS 与诱饵域名包括 `blackshelter[.]org`、`rednosehorse[.]com`、`deski[.]fastcloudcdn[.]com`、`slowlysmiling[.]fastcloudcdn[.]com`、`cloudfasterapp[.]com`、`fastcloudcdn[.]com` 等；C2 域名为 `askforupdate[.]org`；相关样本 SHA-256 哈希为 `e1202c017c76e06bfa201ad6eb824409c2529e887bdaf128fc364bdbc9e1e214`（FrigidStealer Safari 主题，2025-01-20）与 `274efb6bb2f95deb7c7f8192919bf690d69c3f3a441c81fe2a24284d5f274973`（FrigidStealer Chrome 主题，2025-01-19）；同批次跨平台载荷还包括 `ca172f8d36326fc0b6adef9ea98784fd216c319754c5fc47aa91fce336c7d79a`（Marcher Android）、`fbccc8952710a8a50655f4fe3a880c8373411b7ec40e54aabd7eaff3f1d0137b`（DOILoader → Lumma Stealer）与 `d34c95c0563c8a944a03ee1448f0084dfb94661c24e51c131541922ebd1a2c75`（DOILoader → DeerStealer）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（被黑合法网站脚本注入与 TDS 地理/浏览器指纹分流）

* **行为序列与强迫交互**：
  1. 攻击者事先入侵第三方合法网站（常为企业外包托管的网站），向页面源码植入恶意 `<script>` 注入标签；正常业务邮件中附带这些合法站点链接时，用户点击即在不知情的情况下触发注入脚本（TA2726 与 TA2727 均不直接发起钓鱼邮件群发）。
  2. 访客浏览器加载网页时，注入脚本预连接至 TA2726 运营的流量分发系统（TDS，滥用 Keitaro 平台，如 `blackshelter[.]org`、`rednosehorse[.]com` 等域名），并采集访客地理位置、操作系统及浏览器 User-Agent 指纹。
  3. 当 TDS 判定访客位于北美以外地区且运行 macOS 浏览器时，下发二阶段远程加载脚本，在请求 URL 末尾附加实时 Unix 秒级时间戳（`?t=`）防止浏览器缓存，随后将页面重定向至 TA2727 控制的诱饵域名（如 `deski[.]fastcloudcdn[.]com`、`slowlysmiling[.]fastcloudcdn[.]com`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的独立文字话术（该阶段为无感脚本跳转）。

#### 阶段 2：诱导下载（匹配访客浏览器的假冒 Chrome / Safari 更新页）

* **行为序列与强迫交互**：
  1. 受害者被重定向至全屏伪造的浏览器官方更新落地页。TA2727 依据此前过滤出的浏览器 User-Agent 动态切换页面主题与文案：使用 Google Chrome 的访客看到 Chrome 风格更新提示，使用 Safari 的访客看到 Apple 风格更新提示。
  2. 受害者点击页面上的 `"Update"`（更新）按钮后，浏览器立即下载与当前所用浏览器主题对应的 `.dmg` 磁盘映像安装包。
* **真实诱骗原话 / 界面文案**：

> **【Google Chrome 主题假更新页文案】**
> * `"To continue you need to update your browser"`（要继续使用，您需要更新您的浏览器）
> * `"Update"`（更新按钮文案）
> * `"uses the new chromium engine."`（页面说明文案中声称当前站点“使用了新的 Chromium 引擎。”）
>
> **【Safari 主题假更新页文案】**
> * `"Blazing fast. Incredibly private. Requires update to proceed."`（极速体验，极致隐私。需要更新才能继续。）

#### 阶段 3：端内强迫交互与信任旁路（挂载 `.dmg` 与引导右键“打开”绕过 Gatekeeper）

* **行为序列与强迫交互**：
  1. 受害者打开下载的 `.dmg` 磁盘映像后，窗口内展示与受害者浏览器对应的伪造图标（Google Chrome 更新器或 Safari 更新器），并在背景图/说明中附带明确的分步操作指示。
  2. 由于该可执行文件仅采用 ad-hoc 自签名而无有效 Apple Developer ID，若用户按常规习惯直接双击图标，macOS Gatekeeper 会弹出警告并阻止运行。
  3. 攻击者在 `.dmg` 窗口中刻意指导用户“右键点击图标并选择 Open（打开）”；在右键菜单选择打开后，系统虽仍会弹出未验证提示框，但该对话框提供了可点击的 `"Open"` 按钮，从而诱使用户亲手授权放行恶意程序。
  4. 用户确认打开后，内置的 Mach-O 可执行文件启动；该程序基于 Go 语言与 Wails 框架构建，会在用户浏览器中渲染外观逼真的安装器界面，进一步强化“正在安装合法浏览器更新”的心理暗示。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（`.dmg` 挂载窗口操作指引）】**
> * 磁盘映像窗口同时呈现匹配 Google Chrome 或 Safari 的更新器图标与安装引导，明确要求用户不要直接双击，而是通过右键点击该图标并在上下文菜单中选择 `"Open"`（打开）来启动更新程序。

#### 阶段 4：系统密码框诱骗、本地敏感数据采集与 C2 外传

* **行为序列与强迫交互**：
  1. 恶意 Mach-O 进程运行后，立即调用原生 AppleScript 与 `osascript` 工具，在桌面弹出高仿 macOS 系统偏好设置（System Preferences）风格的身份验证弹窗，谎称更新文件需要权限，诱导受害者输入当前 macOS 账户的登录口令。
  2. 获取用户口令（同时维持“更新正在进行”假象）后，脚本通过 `sw_vers -productVersion` 探测 macOS 版本以确定 Safari Cookie 路径：若为 10.14 或 10.15 则读取 `~/Library/Safari/`，否则读取沙盒容器路径 `~/Library/Containers/com.apple.Safari/Data/Library/Cookies/` 下的 `Cookies.binarycookies`。
  3. 随后脚本复制 Apple Notes 备忘录数据库（`~/Library/Group Containers/group.com.apple.notes/NoteStore.sqlite`），并遍历受害者桌面（Desktop）与文稿（Documents）目录，筛选体积小于 51,200 字节（50 KB）且扩展名属于密码或加密货币助记词/密钥相关的文件（`.txt`、`.docx`、`.rtf`、`.doc`、`.wallet`、`.keys`、`.key`、`.env`、`.md`、`.kdbx`）。
  4. 所有搜刮到的凭证、Cookie、备忘录与文档被归集暂存至用户主目录下的工作文件夹中，最终统一打包外传至 C2 服务器 `askforupdate[.]org`。
* **真实诱骗原话 / 界面文案**：

> **【`osascript` 伪造 System Preferences 密码授权弹窗原话】**
> * `"Application needs your permission to update files. Please enter your password."`（应用程序需要您的权限来更新文件。请输入您的密码。）

---

### 真实样本静态逆向与代码对抗特征

* **防缓存二阶段 JS 加载机制**：被黑站点内植入的初始 `<script>` 标签通过 TA2726 TDS 校验访客环境后，动态创建异步 `<script>` 节点并在诱饵脚本 URL 尾部拼接 `Math.floor(Date.now() / 1000)` 时间戳参数，规避浏览器与网络网关缓存。
* **二进制与签名对抗特征**：载荷为跨架构支持 Intel 与 Apple Silicon 的 Mach-O 可执行文件，使用 Go 语言及 Wails 框架（`WailsIO`）编译，仅携带 ad-hoc 自签名（无合法 Apple Developer ID 公证与签名），依赖社会工程学指引用户手动右键“Open”以绕过 Gatekeeper。
* **AppleScript 窃密路径与筛选阈值特征**（基于 Picus Security 报告披露的逻辑还原）：
  * 通过 `do shell script "sw_vers -productVersion"` 兼容新旧两代 macOS Safari Cookie 存储位置（传统 `~/Library/Safari/` 与沙盒化 `~/Library/Containers/com.apple.Safari/Data/Library/Cookies/`）。
  * 定向提取 `NoteStore.sqlite` 备忘录库，并对桌面/文稿文件施加严格的大小阈值（`< 51200` 字节，即 50 KB）与 10 类敏感扩展名白名单过滤（`txt`、`docx`、`rtf`、`doc`、`wallet`、`keys`、`key`、`env`、`md`、`kdbx`），避免打包大型无关文件拖慢外传速度。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: Update on Fake Updates & FrigidStealer](https://www.proofpoint.com/us/blog/threat-insight/update-fake-updates-two-new-actors-and-new-mac-malware)
  * [Picus Security: FrigidStealer Explained](https://www.picussecurity.com/resource/blog/frigidstealer-explained-macos-infostealer-and-gatekeeper-bypass)
