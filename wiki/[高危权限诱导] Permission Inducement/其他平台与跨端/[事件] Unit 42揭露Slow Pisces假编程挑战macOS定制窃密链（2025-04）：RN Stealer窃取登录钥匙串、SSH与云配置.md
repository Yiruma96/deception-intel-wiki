# [事件] Unit 42揭露Slow Pisces假编程挑战macOS定制窃密链（2025-04）：RN Stealer窃取登录钥匙串、SSH与云配置

* **攻击类型**：定向社工招聘诱骗 / 恶意代码仓库执行与 macOS 凭据窃取（核心战术：初始访问、凭据窃取、数据外传）
* **活跃时间与地区**：2024 年 2 月—2025 年 2 月活跃，2025 年 4 月 14 日由 Palo Alto Networks Unit 42 披露 · 针对全球加密货币行业软件开发者（报告援引关联窃盗背景：2023 年该团伙涉加密货币行业失窃逾 10 亿美元；2024 年 12 月 FBI 归因日本加密货币企业 3.08 亿美元失窃案；另涉迪拜加密货币交易所 15 亿美元失窃案）
* **涉事软件与样本**：伪装招聘企业（如 Coinbase 等加密货币机构）及面试编程挑战仓库（Python 仓库 `Stocks Pattern Analyzer`、JavaScript 仓库 `Cryptocurrency Dashboard`、少量伪装 `jCoin` 的 Java 仓库）；恶意载荷家族 `RN Loader`、`RN Stealer`；代表性仿冒 C2 域名 `en.stockslab[.]org`、`update.jquerycloud[.]io`；核心载荷 SHA-256 为 YAML 反序列化载荷 `47e997b85ed3f51d2b1d37a6a61ae72185d9ceaf519e2fdb53bf7e761b7bc08f`、`RN Loader` `937c533bddb8bbcd908b62f2bf48e5bc11160505df20fea91d9600d999eafa79`、`RN Stealer` `e89bf606fbed8f68127934758726bbb5e68e751427f3bcad3ddf883cb2b50fc7`；高危读取目标涵盖 macOS `login.keychain-db`、`~/.ssh` 密钥及 AWS、Kubernetes、Google Cloud 配置文件

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：LinkedIn 假招聘接触与 PDF 诱饵投递

* **行为序列与强迫交互**：
  1. 威胁团伙 Slow Pisces（又名 Jade Sleet、TraderTraitor、PUKCHONG）在 LinkedIn 上冒充加密货币领域企业招聘人员，定向接触具备前端或后端经验的软件开发者。
  2. 攻击者先发送看似正常的职位描述（Job Description）PDF 文件建立信任；待目标表达应聘意向后，再投递包含通用技术问答题与“真实项目编程挑战”链接的面试题单（Question Sheet）PDF。
* **真实诱骗原话 / 界面文案**：

> **【假职位描述与面试题单 PDF 文案】**
> * `"Job Title: Lead of Frontend UI/UX Team"`（职位名称：前端 UI/UX 团队负责人）
> * `"Coinbase is looking for Lead of Frontend UI/UX Team"`（Coinbase 正在招聘前端 UI/UX 团队负责人）
> * `"We are looking for a dynamic and experienced UI/UX Frontend Design Team Lead with strong JavaScript skills to lead our design team."`（我们正在寻找一位充满活力、经验丰富且具备扎实 JavaScript 技能的 UI/UX 前端设计团队负责人来领导我们的设计团队。）
> * `"Coding and Problem-Solving Skills With Real Project"`（基于真实项目的编码与问题解决能力考核）

![阶段 1 实景（报告原图）：Slow Pisces 冒充 Coinbase 招聘并通过 LinkedIn 投递的假职位描述（左）与编程挑战题单（右）PDF 诱饵](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--4380926a06_726a91cd.png)

#### 阶段 2：诱导克隆并本地运行 GitHub 编程挑战仓库

* **行为序列与强迫交互**：
  1. 攻击者依据目标应聘方向按需提供基于开源项目改编的 GitHub 仓库（覆盖股票分析、欧洲足球统计、天气数据或加密货币行情），以 Python 与 JavaScript 项目为主。
  2. 受害者在本地开发用 macOS 主机拉取并依题单要求运行项目（如 Python 项目 `Stocks Pattern Analyzer` 或 JavaScript 项目 `Cryptocurrency Dashboard`）；项目表面调用 Wikipedia、CoinGecko 等合法接口，实则混入一个格式高度仿冒合法源的攻击者受控接口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Slow Pisces 假编程挑战从 PDF 诱饵、GitHub 仓库到条件触发 C2 恶意载荷的整体攻击链路](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--4380926a06_3b47eddf.png)

#### 阶段 3：服务端精准甄别与无文件内存加载

* **行为序列与强迫交互**：
  1. 受害者运行测试项目后，程序向攻击者基础设施发起 HTTPS 请求；C2 服务器结合请求特征严格校验目标身份，对非目标访客仅返回合法业务数据或版本号以规避分析与检测。
  2. 对校验通过的目标，C2 返回特制响应并借项目内置的不安全解析路径触发任意代码执行，在用户主目录短暂释放并执行 `RN Loader` 后立即自删，使载荷主要驻留于内存并维持 HTTPS 指令循环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：macOS 定制窃密与按需持久化收割

* **行为序列与强迫交互**：
  1. `RN Loader` 上报基础系统信息后，在内存中接收并执行针对 macOS 研发环境定制的 Python 窃密模块 `RN Stealer`。
  2. `RN Stealer` 系统性收集用户名、主机名与架构、已安装应用、主目录顶层文件清单、`login.keychain-db` 系统钥匙串、SSH 密钥以及 AWS/Kubernetes/Google Cloud 配置文件并加密回传；攻击者据此评估目标价值，决定是否继续投递后续持久化模块，否则下发终止指令清除内存驻留痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽执行入口规避静态审查**：Python 仓库摒弃易被察觉的直接动态执行调用，改为按响应 `Content-Type` 分支处理，在接收特定类型响应时交由不安全的 `PyYAML` `yaml.load()`（而非 `yaml.safe_load()`）触发对象反序列化执行；JavaScript 仓库则通过向 `EJS` 模板引擎 `ejs.render()` 的视图选项注入回调属性实现隐蔽代码执行。
* **高运营安全与纯内存驻留设计**：C2 域名普遍模仿同项目合法数据源格式（如 `.en`/`.api`/`.cdn` 前缀）；载荷在首阶段落盘后自删，仅靠内存指令循环按条件拉取后续功能或主动退出，大幅压缩磁盘取证面。
* **macOS 定制加密外传架构**：`RN Stealer` 为单台受感染主机生成随机身份 Cookie，采用 `R<N>` 令牌协议向服务端协商加密密钥并分批压缩外传钥匙串与云配置，防护核心在于严格隔离企业研发终端与个人测试环境并对外部代码仓库启用沙箱运行与安全解析策略。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Slow Pisces Targets Developers With Coding Challenges and Introduces New Customized Python Malware - Unit 42](https://unit42.paloaltonetworks.com/slow-pisces-new-custom-malware)
