# [事件] HandBrake官方下载镜像站遭入侵替换木马化磁盘映像诱导输入系统密码植入OSX.Proton窃密案

* **攻击类型**：供应链镜像投毒 / macOS 凭据窃取木马（`OSX/Proton.B`）
* **活跃时间与地区**：2017-05（漏洞/补丁披露日期 2017-05-06，Tenable 插件发布日期 2017-05-11，更新于 2026-05-21） · 全球 macOS 用户
* **涉事软件与样本**：伪装载体 `HandBrake`（`HandBrake.app`，CPE `x-cpe:/a:handbrake:handbrake`）；恶意家族 `OSX/Proton.B` 后门木马；本地落地与持久化路径 `~/Library/LaunchAgents/fr.handbrake.activity_agent.plist`、`~/Library/RenderFiles/activity_agent.app`、`~/Library/VideoFrameworks/proton.zip`；检测插件 `macosx_handbrake_backdoor.nasl`（Nessus Plugin ID `100128`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方下载镜像遭入侵与木马包投递

* **行为序列与强迫交互**：
  1. 攻击者入侵分发 `HandBrake` 的软件下载镜像站点，在短暂窗口期内将正常分发版本替换为捆绑 `OSX/Proton.B` 后门木马的安装包。
  2. macOS / Mac OS X 用户从受感染镜像下载并安装受影响版本的 `HandBrake.app`（`CPE: x-cpe:/a:handbrake:handbrake`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：本地组件释放与持久化驻留

* **行为序列与强迫交互**：
  1. 木马化的 `HandBrake` 安装或启动后，在用户主目录下释放并写入持久化代理与载荷文件。
  2. 系统目录 `~/Library/LaunchAgents/` 下生成 `fr.handbrake.activity_agent.plist` 启动项，同时在 `~/Library/RenderFiles/activity_agent.app` 与 `~/Library/VideoFrameworks/proton.zip` 落地核心恶意组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：敏感凭据窃取与远程代码执行

* **行为序列与强迫交互**：
  1. 驻留后的 `OSX/Proton.B` 后门木马允许未认证的远程攻击者直接控制受感染 macOS 主机，执行任意代码并继续下载额外恶意文件。
  2. 木马针对性窃取并外传系统敏感信息，核心目标覆盖用户 `OSX KeyChain` 钥匙串密码库与各类浏览器存储密码，导致受影响主机在清除驻留项后仍需全面重置钥匙串及浏览器内全部口令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制校验识别**：安全检测插件（`macosx_handbrake_backdoor.nasl`）通过比对受感染 `HandBrake` 二进制校验和识别是否命中 `OSX/Proton.B` 后门投毒版本。
* **持久化与驻留路径架构**：木马借用 `fr.handbrake` 命名伪装为 HandBrake 附属服务，通过用户级 LaunchAgent（`fr.handbrake.activity_agent.plist`）绑定 `~/Library/RenderFiles/activity_agent.app` 实现登录后持续激活，并在 `~/Library/VideoFrameworks/proton.zip` 留存负载压缩包。
* **高危数据面影响**：直接针对 macOS 系统级 `OSX KeyChain` 与浏览器本地凭据存储进行外传窃取，同时具备远端指令执行与二次投递能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [HandBrake OSX/Proton.B Trojan Backdoor Technical Advisory](https://www.tenable.com/plugins/nessus/100128)
