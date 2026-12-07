# Unit 42揭露Slow Pisces假编程挑战macOS定制窃密链（2025-04）：RN Stealer窃取登录钥匙串、SSH与云配置

- **追踪批次**：`Hop-197B`（macOS 高危权限诱导专项）
- **涉及地区**：全球（软件与加密开发者）
- **披露/更新时间**：2025-04-14
- **§0 准入自检**：具备完整App/界面诱骗环节（Slow Pisces团伙借假招聘与编程挑战项目诱导macOS开发者在本地执行定制Python恶意脚本RN Stealer，定向窃取login.keychain-db、SSH私钥以及AWS/Kubernetes/GCP云配置文件），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Palo Alto Networks Unit 42于2025年4月披露高级威胁团伙`Slow Pisces`针对软件开发者的定向社工渗透活动。攻击者以技术岗位招聘和“在线编程挑战（Coding Challenges）”为诱饵，诱骗开发者在本地macOS工作站拉取并运行包含定制Python窃密木马`RN Stealer`的测试工程。Unit 42在受感染macOS主机上回收的定制样本显示，攻击者专门面向Mac研发环境做了精细化适配，系统性窃取用户名与硬件架构、已安装应用列表、主目录顶层文件清单、存储系统保存凭据的`login.keychain-db`数据库、本地SSH密钥以及AWS、Kubernetes和Google Cloud配置文件。

## 2. 端侧四阶段交互链

1. **定向开发者招聘与编程挑战诱饵**：`Slow Pisces`冒充科技或加密企业招聘方联系开发者，发送伪装成面试考核任务的编程挑战代码包。
2. **诱导在macOS宿主机本地运行挑战工程**：受害者在日常开发用Mac上解压并启动测试项目，无感触发内嵌的定制Python载荷`RN Stealer`。
3. **全面枚举Mac环境与高价值研发凭据**：脚本迅速采集主机基础画像、已装应用清单、主目录内容，并定向定位`login.keychain-db`、`~/.ssh`以及AWS/K8s/GCP云配置文件。
4. **打包回传赋能云端与供应链横向渗透**：将窃取的钥匙串与云凭据外传至攻击者基础设施，直接危及开发者所在企业的生产云集群与代码仓库。

## 3. 核心要点提炼

- 典型面向macOS开发者群体的“假编程挑战 + 定制Python窃密脚本（`RN Stealer`）”高价值凭据收割链。
- 同时瞄准`login.keychain-db`与SSH/AWS/K8s/GCP云凭据，单台开发者Mac失守即可引发企业级云资产连锁沦陷。
- 要求开发者在隔离沙箱/容器内运行任何外部面试代码，并在端侧严格审计Python/Node进程读取`~/.ssh`、`~/.aws`与`login.keychain-db`。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对研发Mac终端实施外部下载代码仓库与脚本的风险隔离策略，提示使用临时容器或虚拟机运行面试测试项目。
- **HSDR（端侧行为检测）**：建立“Python/解释器进程从下载目录启动 -> 连续枚举`~/.ssh`、`~/.aws`、`~/.kube`、`~/.config/gcloud`及`~/Library/Keychains/login.keychain-db` -> 打包外传”的高危窃密告警。
- **page-tagger（界面语义识别）**：在招聘沟通与代码托管页面识别高风险“下载运行本地编程测试包”社工诱导特征。
- **3B Agent（端侧智能决策）**：一旦捕获非系统授权的Python脚本尝试读取`login.keychain-db`或云凭证目录，立即挂起进程并向开发者弹出凭据窃取拦截告警。

## 5. 一手验证来源

- [Slow Pisces Targets Developers With Coding Challenges and Introduces New Customized Python Malware - Unit 42](https://unit42.paloaltonetworks.com/slow-pisces-new-custom-malware/)
