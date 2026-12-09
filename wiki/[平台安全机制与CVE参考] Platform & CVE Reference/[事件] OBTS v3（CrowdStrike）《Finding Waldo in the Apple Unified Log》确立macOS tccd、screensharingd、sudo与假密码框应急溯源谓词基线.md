# [事件] OBTS v3（CrowdStrike）《Finding Waldo in the Apple Unified Log》确立macOS tccd、screensharingd、sudo与假密码框应急溯源谓词基线

* **攻击类型**：高仿系统密码提示诱骗与提权/远控后渗透（基于 Apple Unified Log 的端侧溯源框架）
* **活跃时间与地区**：2019 年 11 月 4 日（CrowdStrike 模拟应急响应场景时间；OBTS v3 公开时间为 2020 年 3 月） · 全球 macOS 终端环境 · 单份统一日志归档常规覆盖 28–30 天（约 3000 万–5000 万条记录，归档体积 400–800 MB，展开为纯文本约 2–9 GB）
* **涉事软件与样本**：模拟场景涉及请求系统密码的未知应用（Unknown Application）及系统核心守护进程（`tccd`、`screensharingd`、`ScreensharingAgent`、`sudo`、`loginwindow`/`Security`、`securityd`、`sshd`、`kextd` 等）；取证与解析工具涉及原生 `log` 命令、Yogesh Khatri `UnifiedLogReader`、BlackBag `BlackLight` 与 CrowdStrike `AutoMacTC`（`https://github.com/CrowdStrike/automactc`）；原文未披露具体恶意家族名称、哈希或本地样本归档。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：终端性能异常与假系统密码框接触

* **行为序列与强迫交互**：
  1. 在 CrowdStrike 设定的应急响应演练场景中，多名用户反馈 macOS 终端运行明显变慢。
  2. 随后终端桌面出现来自未知应用的交互弹窗，直接要求用户输入系统账户密码以诱导凭据泄露。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 未知应用向终端用户弹出提示，要求其输入系统账号密码（原文表述：“An unknown application requested the user type their password”）。

#### 阶段 2：提权、隐私权限突破与远程会话衍生风险

* **行为序列与强迫交互**：
  1. 围绕可疑应用与入侵路径，攻击链涉及借助本地提权（`sudo`）、钥匙串解锁、TCC 隐私权限访问以及潜在的远程登录（SSH）或屏幕共享服务（`screensharingd`）控制终端。
  2. 上述跨进程交互与认证事件由 macOS 系统统一采集至 Apple Unified Log 存储结构中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：统一日志采集与跨版本解析校验

* **行为序列与强迫交互**：
  1. 响应人员在实时系统使用 `log collect` / `log show`，或从磁盘取证镜像提取 `/private/var/db/diagnostics`（`.tracev3` 文件）与 `/private/var/db/uuidtext` 支持文件重组 `.logarchive` 归档。
  2. 结合原生 `log show` 与 `UnifiedLogReader` 等第三方工具解析日志，并核验 macOS 10.14.6 与 10.15.3 环境下 `log show --timezone UTC` 对部分时间戳记录的解析差异缺陷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：面向高危行为的谓词过滤与时间线还原

* **行为序列与强迫交互**：
  1. 放弃低效的全量文本转储检索，改为依据时间窗（`--start` / `--end` / `--last`）、体积限制（`--size`）与进程/子系统谓词对 `logarchive` 进行精准裁剪。
  2. 按认证、提权、屏幕共享与时间线主轴交叉核验关键事件，定位入侵源头并阻断后续扩散。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple Unified Log 存储与分级机制**：统一日志按 `subsystem` 与 `category` 组织记录；其中 Default、Error、Fault 级别默认持久化至磁盘，Info 级别驻留内存，Debug 级别默认不启用，提取分析时需按需在 `log show` 中附加对应标志位以防漏检。
* **两大高阶溯源过滤维度**：
  1. **权限审批与凭据解锁类**：通过 `tccd` 进程监控 TCC 隐私授权与越权访问违规，并关联 `loginwindow`（`Security` 发送方）的 `keychain.db` 解锁及 `com.apple.securityd` 会话生命周期记录。
  2. **特权执行与远程会话类**：围绕 `sudo` 捕获高权限命令行活动，并结合 `screensharingd` / `ScreensharingAgent` 与 `sshd` 追踪远程桌面及命令行认证成败事件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Finding Waldo in the Apple Unified Log - OBTS v3 (CrowdStrike)](https://objectivebythesea.org/v3/talks/OBTS_v3_jMusunuri_eMartin.pdf)
