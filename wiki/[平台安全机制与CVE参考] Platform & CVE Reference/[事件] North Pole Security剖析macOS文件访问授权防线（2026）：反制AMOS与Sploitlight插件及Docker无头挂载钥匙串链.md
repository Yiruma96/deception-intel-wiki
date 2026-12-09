# [事件] North Pole Security剖析macOS文件访问授权防线（2026）：反制AMOS与Sploitlight插件及Docker无头挂载钥匙串链

* **攻击类型**：macOS 用户态越权文件读取与 TCC 旁路窃密（高敏凭据/钥匙串/云密钥/AI 缓存窃取与文件系统访问控制）
* **活跃时间与地区**：2026（援引 Jamf 2026 Security 360 报告） · 全球 macOS 企业与个人研发终端 · 定量指标：Jamf 2026 Security 360 报告指出窃密木马（Infostealers）已从几乎为零激增至占全部 Mac 恶意软件近三分之一（`nearly a third of all Mac malware`），其中以 `Atomic Stealer` 为主导；方案涵盖 `9` 类核心高敏路径防线配方
* **涉事软件与样本**：恶意家族与漏洞：`Atomic Stealer (AMOS)`、`Banshee`、`Cthulhu`、`Sploitlight`（`CVE-2025-31199`）；目标应用、路径与签名标识：Google Chrome（`/Users/*/Library/Application Support/Google/Chrome/*/Cookies`）、Safari、Slack（`~/Library/Application Support/Slack/Cookies`）、Keychain（`~/Library/Keychains/`）、SSH/云凭据与环境文件（`~/.ssh/`、`~/.aws/credentials`、`~/.kube/config`、`.env`）、Spotlight 插件目录（`~/Library/Spotlight`、`/Library/Spotlight`）、`sudoers`（`/private/etc/sudoers`、`/private/etc/sudoers.d/*`）、Docker Desktop（`~/Library/Group Containers/group.com.docker/`，官方 Team ID `9BNSXJN65R`）、`1Password` 加密库（`~/Library/Group Containers/*.1password/`）；防护平台：Santa（Apache 2.0 开源端侧代理）与 Workshop（File Access Authorization）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：用户态运行与同用户文件权限继承

* **行为序列与强迫交互**：
  1. `Atomic Stealer (AMOS)`、`Banshee`、`Cthulhu` 等 macOS 窃密木马在当前登录用户权限下落地执行。
  2. 由于 macOS 原生缺乏同用户空间进程间的文件读写隔离机制，任何以当前用户身份启动的程序均可直接访问该用户的浏览器数据、钥匙串文件与研发密钥目录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：绕过 Keychain API 与 TCC 隐私边界的窃密路径

* **行为序列与强迫交互**：
  1. **原生 API 旁路与假弹窗套取口令**：AMOS 不调用 Keychain API 而是直接从磁盘拷贝 `~/Library/Keychains/` 原始数据库至临时目录，并弹出伪造密码框套取用户系统登录密码以供离线解密。
  2. **未签名 Spotlight 插件绕过 TCC（`CVE-2025-31199`）**：Sploitlight 攻击将未签名 `.mdimporter` 插件投递至 `~/Library/Spotlight`，借系统索引加载机制绕过 TCC 授权读取 Apple Intelligence 数据（含地理位置与人脸识别缓存）。
  3. **篡改 Docker 配置无头挂载**：攻击者修改 Docker Desktop 配置文件开启无头容器模式，在无任何图形界面提示的情况下将 Keychain 挂载为容器卷直接外传凭据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * AMOS 通过伪造系统登录密码提示框套取用户登录密码，再离线解密从磁盘直接拷出的 Keychain 数据库（`"harvesting the user's login password via a fake prompt"`）。

#### 阶段 3：高敏会话 Cookie 与云基础设施密钥收割

* **行为序列与强迫交互**：
  1. 恶意进程直接读取 Chrome 与 Slack 磁盘 `Cookies` 文件（无需启动浏览器进程），在数秒内完成会话令牌外传，借此绕过 MFA 冒充合法用户身份。
  2. 同步扫描收割 `~/.ssh/id_rsa`、`~/.aws/credentials`、`~/.kube/config`、项目源码及 `.env` 配置文件，实现生产基础设施无密码接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：基于进程签名身份的文件访问授权（FAA）端侧阻断

* **行为序列与强迫交互**：
  1. 在端点部署 Santa 与 Workshop 的 File Access Authorization（FAA）策略，从文件系统读取前拦截越权访问，突破“同用户即全可读”的默认架构边界。
  2. 按两类模型下发规则：其一为**数据中心规则**（锁定高敏路径仅允许指定 `Team ID` 与 `Signing ID` 进程读取，如 Chrome Cookie 仅放行 Chrome、Docker 配置仅放行官方 Team ID `9BNSXJN65R`、Spotlight 目录限定 Apple 索引进程）；其二为**进程中心规则**（将 `/usr/bin/rsync` 等工具沙箱化，仅允许访问指定工作目录）。
  3. 规则上线前先以 Audit 模式观测基线影响再切换 Enforce 强制阻断，并将所有放行与拦截记录（含进程、路径、签名身份、Team ID 与时间戳）实时流式接入 SIEM。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [File Access Authorization | Workshop - North Pole Security](https://northpole.security/features/file-access-authorization)
