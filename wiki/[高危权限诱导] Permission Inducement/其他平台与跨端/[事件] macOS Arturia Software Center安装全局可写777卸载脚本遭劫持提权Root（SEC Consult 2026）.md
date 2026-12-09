# [事件] macOS Arturia Software Center安装全局可写777卸载脚本遭劫持提权Root（SEC Consult 2026）

* **攻击类型**：高危权限诱导 · 不安全文件权限与本地特权提升
* **活跃时间与地区**：2026-01-02 由 SEC Consult Vulnerability Lab（Florian Haselsteiner，Office Vienna）发现，2026-01-05 至 2026-02-25 多次联系厂商均未获回应，2026-03-18 公开披露（编号 `CVE-2026-24063`，同通告关联 `CVE-2026-24062`） · 影响全球 macOS 端 Arturia Software Center 用户，截至披露无官方补丁
* **涉事软件与样本**：`Arturia Software Center MacOS`（测试受影响版本 `2.12.0.3157`，验证环境为开启 SIP 的 `macOS 26.2`）；涉事特权组件 `com.Arturia.InstallHelper`；受影响脚本路径示例 `/Library/Arturia/Acid V/Acid V.vst3/Contents/Resources/uninstall.sh`（文件权限 `0777`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：全局可写卸载脚本落地

* **行为序列与强迫交互**：
  1. 用户通过 macOS 版 Arturia Software Center 安装音频插件（通告中以 VST 插件 `Acid V` 为例）时，安装流程在 `root:wheel` 属主的系统目录下写入 `uninstall.sh` 卸载脚本。
  2. 该脚本及其所在资源目录均被赋予了 `777`（任意本地用户可读、可写、可执行）的宽松文件系统权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：本地低权限篡改脚本内容

* **行为序列与强迫交互**：
  1. 由于脚本缺乏写保护边界，本机任意非特权进程均可直接修改 `uninstall.sh` 文件内容，将恶意逻辑植入原本合法的系统维护脚本中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：特权卸载触发与 Root 权限提升

* **行为序列与强迫交互**：
  1. 当用户通过 Arturia Software Center 图形界面触发插件卸载，或由攻击者借助同组件缺失客户端签名校验的 `com.Arturia.InstallHelper` 特权 XPC 服务（`CVE-2026-24062`）主动触发卸载指令时，特权 Helper 将以 Root 身份执行目标 `uninstall.sh`。
  2. 被篡改的脚本随即在系统最高权限上下文中运行，实现稳定的本地权限提升（在 SIP 开启状态下依然有效）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键权限与调用边界缺陷**：
  * **文件权限失控**：插件资源目录（如 `/Library/Arturia/Acid V/Acid V.vst3/Contents/Resources`）及内部 `uninstall.sh` 虽归属 `root:wheel`，但权限位为 `-rwxrwxrwx`（`0777`），破坏了特权脚本的完整性保护。
  * **特权执行链**：卸载操作经由 XPC 向 `com.Arturia.InstallHelper` 发送卸载指令（`UNINSTA`），由特权服务直接以 Root 身份执行指定脚本路径，且缺乏对目标脚本权限位、完整性及调用方签名的严格校验。
* **核心架构缓解思路**：安装器写入的系统级维护脚本及父目录应严格收敛为仅 Root 可写；特权 Helper 在执行任何外部脚本前须验证文件属主、非全局可写权限位以及调用方代码签名，并尽量以原生受控逻辑替代外部 Shell 脚本执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SEC Consult — Multiple Privilege Escalation Vulnerabilities in Arturia Software Center macOS (World-Writable 777 uninstall.sh)](https://sec-consult.com/vulnerability-lab/advisory/multiple-privilege-escalation-vulnerabilities-in-arturia-software-center-macos)
