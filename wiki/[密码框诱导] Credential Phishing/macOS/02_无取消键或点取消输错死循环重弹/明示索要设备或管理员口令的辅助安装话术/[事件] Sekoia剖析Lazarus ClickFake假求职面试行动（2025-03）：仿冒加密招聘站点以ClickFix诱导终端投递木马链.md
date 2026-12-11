# [事件] Sekoia剖析Lazarus ClickFake假求职面试行动（2025-03）：仿冒加密招聘站点以ClickFix诱导终端投递木马链

* **攻击类型**：高危权限诱导 · ClickFix 命令诱导与假求职面试社会工程学（跨平台远控与信息窃密）
* **活跃时间与地区**：2025 年 2 月被 Sekoia TDR 发现，2025 年 3 月披露（延续自 2022 年 12 月持续至今的 Contagious Interview 行动） · 面向全球加密货币行业求职者 · 调查覆盖数十个仿冒面试网站、184 份面试邀请，涉及 14 家加密相关企业（含 9 家 CeFi 平台与 1 家 DeFi 平台，全部针对业务、产品、资管等非研发管理岗位）
* **涉事软件与样本**：归属朝鲜背景组织 `Lazarus`；仿冒企业包括 Coinbase、KuCoin、Kraken、Circle、Securitize、BlockFi、Tether、Bybit、Robinhood、Archblock 等；恶意家族包括解释型跨平台 Go 后门/窃密器 `GolangGhost`（`nvidiaupdate.go` / `server.go`）及 macOS 密码窃密器 `FrostyFerret`（又名 `ChromeUpdateAlert`，伪装名 `DriverPackX.app` / `RDriverUpdate`，仿冒 Chrome 图标）；代表性基础设施含仿冒站点 `vid-crypto-assess[.]com`、`blockchainjobassessment[.]com`，暂存域 `api.smartdriverfix[.]cloud`，以及硬编码 C2 服务器；代表性载荷组件包括 Windows 端 `nvidiaupdate.zip`、`update.vbs`、`nvidia.js`、`go_batch.bat` 与 macOS 端 `coremedia.sh`、`VCam-amd.zip`/`VCam-intel.zip`、`cloud.sh`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向加密行业假招聘邀约与仿冒站点铺垫

* **行为序列与强迫交互**：
  1. 攻击者在 LinkedIn、X 等社交平台主动联系目标候选人，发送带有专属邀请路径（`/invite/[UUID]`）的假面试网站链接。与过往主攻软件开发者的行动不同，本次邀约全部聚焦业务发展、产品与资产管理等非技术岗位，利用受众相对有限的终端安全辨识能力提高转化率。
  2. 受害者访问站点后，在高度仿真的面试向导下依次填写联系表单、回答三道加密货币开放式问题并进入面试准备环节，借正常求职流程逐步建立信任。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者在社交平台私信中向目标表达招聘兴趣，并建议对方访问指定第三方面试站点完成简短的远程面试，以便进一步了解候选人背景。

#### 阶段 2：伪造摄像头驱动故障与 ClickFix 弹窗诱导

* **行为序列与强迫交互**：
  1. 当面试流程进入开启摄像头录制自我介绍视频的环节时，页面故意抛出音视频访问受阻错误，声称系统摄像头驱动存在缓存竞争条件故障。
  2. 站点根据浏览器 `User-Agent` 动态区分 Windows 与 macOS 环境，分别展示对应系统的图文指引，要求受害者通过快捷键唤起命令行或终端，复制并执行页面提供的“自动更新驱动”网络拉取命令。
* **真实诱骗原话 / 界面文案**：

> **【Windows 端假摄像头故障与修复弹窗文案】**
> * `"Access to your camera or microphone is currently blocked. The camera drive discoverer on Windows has a race condition in its cache usage. ... Here is the solution identified for the issue. Open Command Prompt on Windows: Press Windows Key + R to open the Run dialog. Type cmd and press Enter. This opens the Command Prompt. Update Camera drivers on Windows: To automatically update the latest drivers for Windows, use the following curl command."`（您当前无法访问摄像头或麦克风。Windows 摄像头驱动发现组件在缓存访问中存在竞争条件……已定位解决方案：按 Windows 键 + R 打开“运行”窗口，输入 cmd 并按回车打开命令提示符；请使用下方 curl 命令自动更新最新驱动。）
>
> **【macOS 端假驱动故障与修复弹窗文案】**
> * `"Access to your camera or microphone is currently blocked. The Camera drive discoverer on macOS has a race condition in its cache usage. ... Open Terminal on MacOS: Press Command (⌘) + Space on your keyboard. This opens Spotlight Search. In the search bar that appears, type 'Terminal' Enter, and the Terminal application will open. Update FFMPEG Drivers on MacOS: To automatically update the latest FFMPEG Drivers for MacOS, use the following curl command."`（您当前无法访问摄像头或麦克风。macOS 摄像头驱动发现组件在缓存访问中存在竞争条件……按 Command + 空格打开聚焦搜索并输入 Terminal 打开终端；请使用下方 curl 命令自动更新 macOS 最新 FFMPEG 驱动。）

#### 阶段 3：跨平台分阶段投递与持久化驻留

* **行为序列与强迫交互**：
  1. 受害者在终端中手动执行页面提供的下载执行管道后，绕过了传统浏览器文件下载拦截；暂存服务器同时校验请求的 `User-Agent`，若环境不符则下发正常图片或真实驱动压缩包作为反分析诱饵。
  2. **Windows 投递链**：首阶段下载解压后由脚本启动内嵌 NodeJS 下载器获取二阶段压缩包并解压至临时目录，随即写入当前用户开机自启注册表项（`NvidiaDriverUpdate`）实现持久化，并借附带虚假更新进度条的批处理启动器静默运行 `GolangGhost`。
  3. **macOS 投递链**：首阶段脚本按处理器架构（Intel 或 Apple Silicon）下载伪装压缩包至 `/var/tmp/VCam/` 并解压，写入 `LaunchAgents` 持久化配置（`com.drive.plist`）指向后续启动脚本以运行 `GolangGhost`，并同步拉起 `FrostyFerret`（`DriverPackX.app`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体文字话术（Windows 端向用户呈现伪造的驱动安装进度条）。

#### 阶段 4：仿冒原生密码框窃密与远控收割

* **行为序列与强迫交互**：
  1. 在 macOS 端，`FrostyFerret` 冒用 Chrome 图标弹出高度还原原生界面的授权窗口，诱骗用户输入系统登录密码；无论输入为空还是错误，程序均报错提示重试并将收集到的密码上传至 Dropbox 接口（推测用于后续访问钥匙串）。
  2. 双端运行的 `GolangGhost` 在本机生成唯一标识并维持单实例运行，持续向硬编码 C2 回传主机环境信息，并响应远控指令执行文件读写、远程命令执行及基于开源工具改写的 Chrome 浏览器凭据与 Cookie 窃取。
* **真实诱骗原话 / 界面文案**：

> **【macOS FrostyFerret 仿冒原生密码弹窗文案】**
> * `"Please enter your password to proceed."`（请输入您的密码以继续。）
> * `"The password you entered is incorrect. Please try again."`（您输入的密码不正确，请重试。）
>
> **【原文转述话术】**
> * 恶意应用冒用 Chrome 图标与 macOS 原生弹窗外观，声称 Chrome 需要获取用户的摄像头或麦克风访问权限，借此诱骗用户输入系统密码。

---

### 真实样本静态逆向与代码对抗特征

* **模板化 ReactJS 前端框架**：多个假面试站点复用统一 ReactJS 界面与流程向导，单份混淆前端脚本内的结构化 JSON 对象按邀请 UUID 集中定义约 10 组仿冒企业、职位描述、考题与暂存 C2 地址，并配合自动化脚本每日轮换基础设施。
* **解释型 Go 后门与自定义加密协议**：`GolangGhost` 并不编译为独立二进制，而是由随包携带的 Go 运行时直接解释执行源码，规避常规静态特征匹配；其通信模块（`packetMake`）在每次 HTTP POST 上报前动态生成 128 字节密钥对主机与指令数据进行 RC4 加密，并附加密钥与整体 MD5 校验摘要。
* **反检测与溯源规避**：Windows 端提示用户先在运行框输入 `cmd` 再于命令行执行后续操作，使系统 `RunMRU` 历史仅留存常规命令提示符记录，降低单一入口痕迹；同时通过按需返回无害驱动/图片诱饵对抗安全扫描，端侧行为检测重点在于同一父进程短时窗内连续触发网络下载、压缩解压与脚本执行的时序关联。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lazarus ClickFake Interview Campaign: ClickFix Malware - Sekoia](https://blog.sekoia.io/clickfake-interview-campaign-by-lazarus)
