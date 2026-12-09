# [APT] PJobRAT伪装SangaalLite与CChat聊天应用诱导豁免电池优化及授予敏感权限窃密案

* **攻击类型**：高危权限诱导 · 独立网站侧载 / 仿冒具备真实通信功能的即时通讯（IM）应用实施定向间谍监控
* **活跃时间与地区**：2023 年 1 月发现最早样本（托管域名最早注册于 2022 年 4 月），持续运作至 2024 年 10 月（活跃约 22 个月至 2 年半），2025 年初由 Sophos X-Ops 披露（截至报告发布时该战役已暂停或结束）；遥测数据显示全部受害者均位于中国台湾，感染规模较小且属非泛人群的定向目标攻击（该家族此前于 2019–2021 年曾针对印度军事人员）
* **涉事软件与样本**：
  * **伪装应用名称**：`SangaalLite`（安装页面及界面文字亦作 `SaangalLite` / `Saangal Lite`，借用 2021 年战役曾使用的 `SignalLite` 谐音仿冒）与 `CChat`（冒用 Google Play 曾存在的同名合法应用）
  * **分发站点与载体**：多个基于模板搭建的 WordPress 网站（如 `*rk.wordpress.com`、`*ce.wordpress.com` 等，已向 WordPress 举报下线）
  * **恶意家族与检测命名**：`PJobRAT`（Sophos 检测名 `Andr/AndroRAT-M`）
  * **C2 与通信通道**：Google Firebase Cloud Messaging（FCM，端口 `5228`、`443`、`5229`、`5230`，单次指令载荷上限 4,000 字节）下发控制指令 + HTTP 通道上传窃取数据至动态 DNS C2 域名 `westvist[.]myftp[.]org`（指向德国 IP）
  * **涉及权限**：请求豁免电池优化（停止优化电池用量）以及短信、通讯录、设备与应用信息、文档（`.doc`/`.pdf` 等）、媒体文件与麦克风录音等多项高危权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：WordPress 模板站点伪装私密交友平台诱导侧载下载

* **行为序列与强迫交互**：
  1. 攻击者依托多个模板化 WordPress 站点（域名最早于 2022 年 4 月注册）架设独立 APK 下载落地页，将木马包装为强调私密交友或休闲聊天的轻量级即时通讯软件（`SangaalLite` / `SaangalLite` 与 `CChat`）。
  2. Sophos X-Ops 指出，虽然本轮台湾战役的精确引流路径尚无法完全确认（可能结合 SEO 投毒、恶意广告或钓鱼链接），但该团伙过往战役惯用第三方应用商店、入侵合法站点挂马、短链接掩盖真实地址及虚构社交身份诱骗点击。
  3. 受害者在移动端浏览器打开相应 WordPress 站点后，点击页面底部的 `"DOWNLOAD"` 或 `"Download"` 链接下载恶意 APK 安装包并侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【WordPress 伪装下载页 1（`*rk.wordpress.com`）页面文案】**
> * `"Dependable"` / `"sheltered conversation"`（可靠 · 受保护的对话）
> * `"Welcome to Dependable"` / `"This is a platform to make new friends in secure environment."`（欢迎来到 Dependable / 这是一个在安全环境中结交新朋友的平台。）
> * `"DOWNLOAD"`（下载）
>
> **【WordPress 伪装下载页 2（`*ce.wordpress.com`）页面文案】**
> * `"SaangalLite"`
> * `"Join to enjoy with your friends"` / `"Download this app and spend leisure time with your friend"`（加入并与你的朋友尽享时光 / 下载此应用并与你的朋友共度闲暇时光）
> * `"Download"`（下载）

![阶段 1 实景（报告原图）：恶意 WordPress 模板下载页之一，以“Dependable - sheltered conversation”为名宣传安全交友环境并设置灰色 DOWNLOAD 按钮](../../../../assets/report_screenshots/p1_perm/www-sophos-com-45a58c84e0_030e38df.png)

![阶段 1 实景（报告原图）：另一伪装聊天应用 SaangalLite 的 WordPress 下载落地页，底部提供 Download 链接](../../../../assets/report_screenshots/p1_perm/www-sophos-com-45a58c84e0_1fa1d4ef.png)

#### 阶段 2：提供真实可用注册登录与聊天界面降低目标戒心

* **行为序列与强迫交互**：
  1. 受害者侧载并打开 `Saangal Lite` 后，应用展示规范的账号注册与登录界面（支持输入用户名、密码注册或切换已有账号登录）。
  2. 该应用内部集成了真实可用的基础聊天功能（在知晓对方用户 ID 的情况下，受感染用户之间可实际互发消息），以此打消受害者对“空白壳木马”的怀疑；同时，应用在每次启动时主动向控制服务器检查更新，若触发伪装升级逻辑，则弹出“检测到旧版本”对话框诱导下载更新后的恶意负载。
* **真实诱骗原话 / 界面文案**：

> **【Saangal Lite 应用内注册/登录及版本升级诱导弹窗文案】**
> * 注册页面：`"Sign Up"` / `"Username"` / `"Password"` / `"SIGN UP"` / `"Already have account click here"`（注册 / 用户名 / 密码 / 已有账号请点击此处）
> * 升级诱导弹窗：`"Old Version Detected"` / `"Please download and install new version"` / `"DOWNLOAD NEW VERSION"`（检测到旧版本 / 请下载并安装新版本 / 下载新版本）

#### 阶段 3：弹窗诱导豁免电池优化并连环索取多维敏感权限

* **行为序列与强迫交互**：
  1. 应用启动及交互过程中，在请求短信、通讯录、设备信息及文件媒体读写等大批敏感权限的同时，弹出 Android 系统级“停止优化电池用量”授权框。
  2. 弹窗以保证后台运行不被限制为由，诱导受害者点击 `"Allow"`，使恶意进程得以绕过系统后台省电策略长期驻留。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统电池优化豁免诱导弹窗（Saangal Lite）】**
> * `"Stop optimising battery usage?"`
> * `"Saangal Lite will be able to run in the background. Its battery usage won't be restricted."`（是否停止优化电池用量？Saangal Lite 将能够在后台运行，其电池用量将不受限制。）
> * 按钮选项：`"Deny"`（拒绝） / `"Allow"`（允许）

![阶段 2–3 实景（报告原图）：Saangal Lite 端内三联界面实拍——左为诱导关闭后台电池优化的系统授权弹窗，中为 Sign Up 注册/登录界面，右为“Old Version Detected”强制更新弹窗](../../../../assets/report_screenshots/p1_perm/www-sophos-com-45a58c84e0_4e306968.png)

#### 阶段 4：FCM 隐蔽指令下发、远程 Shell 控制与全盘数据回传

* **行为序列与强迫交互**：
  1. 恶意程序通过 Google Firebase Cloud Messaging（FCM）监听 C2 推送的小体积控制指令（最大 4,000 字节），将恶意指令流量混入正常的 Android 云服务通信中以规避网络异常检测。
  2. 接收到指令后，木马收集设备信息、短信、通讯录、文档（如 `.doc`、`.pdf`）、音视频图片文件及实时录音，经由 HTTP 协议上传至动态域名 C2 `westvist[.]myftp[.]org`（指向德国 IP）。
  3. 相比 2021 年版本，本轮 PJobRAT 移除了硬编码的 WhatsApp 消息专项窃取模块，转而新增远程执行 Shell 命令（`_chall_`）能力：攻击者可通过任意 Shell 命令跨应用提取包括 WhatsApp 在内的任意本地数据、尝试对设备提权 Root、以受感染手机为跳板渗透内网其他系统，甚至在任务完成后静默卸载自身抹除痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双通道 C2 架构**：
  * **控制面（FCM）**：利用 `5228`（及 `443`、`5229`、`5230`）端口接收高可信云推送指令；
  * **数据面（HTTP）**：将采集结果直接通过 HTTP POST 传回 `westvist[.]myftp[.]org`。
* **FCM 远程控制指令表**：

| FCM 指令 | 执行功能 |
| :--- | :--- |
| `_ace_am_ace_` | 上传设备短信（SMS） |
| `_pang_` | 上传设备指纹与系统信息 |
| `_file_file_` | 上传指定单个文件 |
| `_dir_dir_` | 上传指定目录下的文件 |
| `__start__scan__` | 扫描并上传媒体文件与文档列表 |
| `_kansell_` | 取消所有排队中的操作任务 |
| `_chall_` | 执行远程 Shell 命令 |
| `_kontak_` | 上传手机通讯录 |
| `_ambrc_` | 录制环境音频并上传 |

* **战术演进对比**：舍弃了旧版专用的第三方聊天记录硬编码窃取逻辑，改为在代码中集成通用 Shell 执行函数，配合应用自带的真实聊天与启动时检查更新机制，显著提升了免杀生存周期与后渗透扩展性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [PJobRAT Makes a Comeback, Takes Another Crack at Chat Apps (SangaalLite & CChat) - Sophos X-Ops](https://www.sophos.com/en-us/blog/pjobrat-makes-a-comeback-takes-another-crack-at-chat-apps)
