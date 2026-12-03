# [事件] GitHub 假 CVE PoC、量化工具仓库与工作区信任（`.suo` / `tasks.json`）自启动及系统密码框诱骗

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2024–2026 · 全球（针对安全研究员、Web3 与 AI 开发者，Windows / macOS）
* **涉事软件与样本**：`PolinRider`（朝鲜关联行动，污染 7,600+ 真实开发者 GitHub 仓库）、`GitVenom`（`06d0d13a4ce73775cf94a4a4f2314490de1d5b9af12db8ba9b01cd14222a2756`）、`ischhfd83`（141 个自动刷提交假外挂/CVE 仓）、`MUT-1244`（假 `LDAPNightmare` 等 CVE PoC）、假量化客户端 `SHub Stealer v2.0`（`9191101893e419eac4be02d416e4eed405ba2055441f36e564f09c19cb26271c`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. AI 养库刷星与污染真实仓库引流** | • **高拟真假 PoC 养库**：用大模型生成专业 README，借自动化脚本每几分钟刷出数千次 Commit，伪装成最新高危漏洞利用代码（如 `CVE-2024-49113`、`Fscan` 解析工具）、`3Commas` 量化机器人或游戏外挂，甚至骗过安全聚合站自动推荐；<br>• **污染真实开发者仓库（PolinRider）**：盗用已感染开发者权限，向 7,600 个真实开源仓静默植入 `.vscode/tasks.json`。 | **【紧急微码更新 / 稀缺漏洞 PoC 诱惑】**<br>针对算力与安全人员邮件诱饵：「Notification: Important CPU Microcode Update for High-Performance Computing (HPC) Users」 |
| **2. 利用开发者肌肉记忆触发项目自启动** | • **VS Code 工作区信任反射点击**：开发者克隆项目并用 VS Code 打开文件夹时，系统弹出原生工作区信任询问框；一旦凭习惯点击信任，隐藏在 `.vscode/tasks.json` 中的 `"runOn": "folderOpen"` 任务立即无感执行恶意终端脚本；<br>• **Visual Studio 打开/编译即中招（GitVenom / Dr.Web）**：将恶意命令藏在二进制隐藏配置 `.suo`（打开解决方案即执行）或 `.csproj`/`.vcxproj` 的 `PreBuildEvent`（填充数千空白字符挤出屏幕可视区）中。 | **【滥用 IDE 原生信任询问弹窗】**<br>VS Code 原生弹窗：「Do you trust the author of the files in this folder?」 |
| **3. 伪造 macOS 系统偏好设置密码框（本地验真死循环）** | 从假 `3Commas` / `Datadog` 仓库跳转执行脚本后，载荷弹出带系统锁图标、标题伪装为 `"System Preferences"` 的密码框，并通过本机目录服务（`dscl`）实时校验开机密码真伪——输错则递增计数报错，强迫重试最多 10 次直至拿到正确开机密码。 | **【伪造系统级密码框与输错计数逼迫】**<br>「Required Application Helper. Please enter password for continue.」<br>输错时提示：「Incorrect password… (n/10)」 |
| **4. 盗刷/收割** | 窃取开机密码解锁 macOS Keychain、提取 SSH 私钥、AWS/云凭证、浏览器密码与硬件钱包客户端资产。 | — |

### 汇聚信源与样本
* [Cloud Security Alliance: PolinRider — North Korea-Linked Campaign Poisons 7,600 Developer GitHub Repositories (2026-11-29)](https://labs.cloudsecurityalliance.org/research/csa-research-note-polinrider-github-repo-poisoning-20261129/)
* [Kaspersky Securelist: The GitVenom Campaign — Cryptocurrency Theft Using GitHub (2025-02-24)](https://securelist.com/gitvenom-campaign/115694/)
* [Datadog Security Labs: Tech Impersonators — ClickFix and macOS Infostealers (`SHub v2.0`) (2026-02-10)](https://securitylabs.datadoghq.com/articles/tech-impersonators-clickfix-and-macos-infostealers/)
* [Datadog Security Labs: MUT-1244 Targets Offensive Security Actors via Fake CVE PoCs (2024-12-13)](https://securitylabs.datadoghq.com/articles/mut-1244-targeting-offensive-actors/)
* [Sophos: The Strange Tale of ischhfd83 — 141 Backdoored GitHub Repositories (2025-06-04)](https://www.sophos.com/en-us/blog/the-strange-tale-of-ischhfd83-when-cybercriminals-eat-their-own)
* [Dr.Web: Threat Actors Target InfoSec Developers on GitHub via `.suo` and `.csproj` (2026-11-05)](https://news.drweb.com/show/?i=15311&lng=en)
