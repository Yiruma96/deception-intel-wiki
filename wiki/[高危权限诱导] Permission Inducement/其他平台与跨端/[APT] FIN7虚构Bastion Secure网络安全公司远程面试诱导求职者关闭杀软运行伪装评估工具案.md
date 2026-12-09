# [APT] FIN7虚构Bastion Secure网络安全公司远程面试诱导求职者关闭杀软运行伪装评估工具案

* **攻击类型**：高危权限诱导 · 虚假网络安全企业招聘面试诱导配置开放环境、禁用虚拟机杀软并运行伪装后渗透工具
* **活跃时间与地区**：约 2020 年起在招聘平台活跃，Gemini Advisory 历时数月调查并于 2021 年 10 月披露（2021 年 11 月 5 日附更正说明；同期微软在 Mandiant Cyber Defense Summit 2021 予以佐证） · 俄罗斯、乌克兰等前苏联地区（面向俄语/乌语 IT 求职者，目标指向企业勒索攻击；背景提及 FIN7 自 2020 年起涉足美国企业勒索） · 为诱导廉价不知情“员工”开出 **800–1,200 美元/月** 薪资（远低于勒索分赃）；背景数据提及 FIN7 历史盗刷行动共窃取逾 2,000 万条支付卡记录、造成逾 10 亿美元损失
* **涉事软件与样本**：虚构公司 `Bastion Secure Ltd.`（亦称 `Bastion Secure`），官网 `www[.]bastionsecure[.]com`（托管于俄罗斯域名注册商 Beget，整站抄袭合法英国安全公司 Convergent Network Solutions Ltd. 的 `cnsgroup.co.uk`）；招聘平台包括 `superjob.ru`（职位编号 `36641469`）、`ua.joblum.com`、`ua.jubee.org`、`rabota.ua`（`company10418701`）、`jobs.ua`（`1603731`）、`moscow.cataloxy.ru`、`remoteworkukraine.com` 及 `zoon.ru`；对外联系电话 `+7 499-642-3420`；虚假办公地址涉及英国盖茨黑德 `16e Follingsby Ave`、以色列特拉维夫 `94 Yigal Alon St. Tower 1`、俄罗斯莫斯科 `Imperia Tower, 12 Presnenskaya Embankment` 及香港湾仔 `Fortis Tower, 77-79 Gloucester Rd`；投送恶意组件为伪装成 `"Command Manager"`（声称授权给 `"Checkpoint Software Inc"`）的 **Carbanak** 客户端及经混淆 PowerShell 脚本加载的 **Lizar/Tirion** 注入器与载荷（支持 `.dll`、`.exe`、`.ps1` 模块）；原文未披露样本 SHA-256 哈希与具体 C2 IP/域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：克隆合法安全厂商官网与虚假招聘引流

* **行为序列与强迫交互**：
  1. FIN7 在此前虚构的 `"Combi Security"` 公司（2018 年被美国司法部曝光后关闭）之后，再次设立虚假网络安全公司 **`Bastion Secure Ltd.`**，注册并搭建官网 `www[.]bastionsecure[.]com`（托管于俄罗斯注册商 Beget）。
  2. 为通过求职者的初步背景核查，FIN7 利用名称混淆策略使公司名贴近真实存在的物理安保公司（如 `Bastion Security Products Ltd` 与 `Bastion Security Group`），并列举 4 处看似国际化的办公地址（分别位于英国、以色列、莫斯科与香港，经核查均为已注销企业旧址、多租户写字楼或未在当地工商注册的虚假地址）。
  3. 官网主体内容直接抄袭合法英国网络安全公司 **Convergent Network Solutions Ltd. (`cnsgroup.co.uk`)**，以至于早期版本在页面文案、源代码电话号码及 `@CNS_Security` 推特组件中仍留有 CNS 痕迹，部分未修复子菜单还会返回俄语 HTTP 404 错误。
  4. Bastion Secure 在自家官网及俄罗斯、乌克兰多家主流招聘与商业信息平台（`superjob.ru`、`ua.joblum.com`、`ua.jubee.org`、`rabota.ua`、`jobs.ua`、`moscow.cataloxy.ru`、`remoteworkukraine.com`、`zoon.ru`）发布高匹配度远程 IT 岗位，招募系统管理员、PHP/Python/C++ 程序员及逆向工程师，提供 **800 至 1,200 美元/月** 的起薪（符合前苏联地区初级 IT 薪资水平），同时留下 `+7 499-642-3420` 联系电话以增强可信度。
* **真实诱骗原话 / 界面文案**：

> **【虚假公司官网 copy 文案（照搬自 CNS 官网，见对比截图）】**
> * `"Securing business data"`（“保护企业数据安全”）
> * `"We offer specialised Public Sector cyber security services"`（“我们提供专业的公共部门网络安全服务”）
> * `"Our penetration testers are some of the most revered in the industry and are at the forefront of new testing techniques."`（“我们的渗透测试人员是业内最受尊敬的专家之一，始终处于新型测试技术前沿。”）
> * `"Managed Security Services"` / `"Consulting and Compliance"` / `"Penetration Testing"`（“托管安全服务” / “咨询与合规” / “渗透测试”）
>
> **【SuperJob 平台招聘主页与职位详情原话（见招聘截图）】**
> * `"Our company, a leader in the field of network security. The security, reliability and ubiquity of sensitive data, as well as the protection of network communications, remain our primary goals."`（“我们公司是网络安全领域的领导者。敏感数据的安全性、可靠性与普及性以及网络通信保护始终是我们的首要目标。”）
> * `"Windows Network Administrator"` / `"Remote work from 9 to 12 hours a day Mon - Fri (lunch break)."`（“Windows 网络管理员” / “远程办公，周一至周五每天 9 至 12 小时（含午休）。”）
> * `"Experience in network administration, from 100 pcs; Basic understanding of Powershell; Knowledge of Windows console utilities"`（“具备 100 台以上终端网络管理经验；具备基本 PowerShell 理解能力；熟悉 Windows 命令行工具”）

![阶段 1 实景（报告原图）：Bastion Secure Ltd. 在俄罗斯招聘网站 superjob.ru 发布的 Windows 网络管理员远程招聘页面（职位编号 36641469）](../../assets/report_screenshots/p1_perm/www-recordedfuture-com-7ef8718894_c783e479.png)

![阶段 1 实景（报告原图）：虚假公司官网 bastionsecure.com（左）与被抄袭的合法安全公司 Convergent Network Solutions Ltd. 官网 cnsgroup.co.uk（右）页面对比](../../assets/report_screenshots/p1_perm/www-recordedfuture-com-7ef8718894_debdfbd3.png)

![阶段 1 实景（报告原图）：bastionsecure.com 漏洞扫描子页（左）直接遗留 CNS 官网文案与 @CNS_Security 推特组件（右）](../../assets/report_screenshots/p1_perm/www-recordedfuture-com-7ef8718894_1001979a.png)

#### 阶段 2：Telegram 远程面试、合约施压与端侧环境配置诱导

* **行为序列与强迫交互**：
  1. Gemini 线人在招聘网站接触 Bastion Secure 的“HR 代表”，对方声称已审阅其简历并对录用其担任 IT 专员很感兴趣。
  2. 当线人表示有意向后，双方通过 **Telegram** 即时通讯消息完成了第一阶段面试（报道指出前苏联地区日常常用 Telegram，但正规企业以此启动职业招聘沟通并不寻常）。
  3. 面试结束后，线人被告知进入正式试用期前必须完成三项前置动作：完成若干测试任务、签署雇佣合同与保密协议（NDA）、以及在个人电脑上安装多个虚拟机并开放网络端口以完成环境配置。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Bastion Secure 的“HR 代表”告知求职者已审阅其简历并有意录用；面试后要求其在进入试用期前必须完成测试任务、签署合同与保密协议（NDA），并要求按指示在电脑上安装多个虚拟机及开放端口完成环境配置。

#### 阶段 3：以“网络安全培训”为由投送工具并重罚禁止虚拟机装杀软

* **行为序列与强迫交互**：
  1. 在第二阶段（练习任务阶段），公司指导线人安装特定平台并执行与岗位日常相符的练习任务，表面上未暴露明显恶意意图。
  2. Bastion Secure 进一步表示愿意为新员工提供网络安全技能培训；在线人表示愿意学习后，公司发送了更多文件，其中包含既可用于合法渗透测试、也可用于恶意攻击的工具包，并借口称公司将培训员工不仅管理客户系统、还要保障其安全，以此合理化这类工具的发放。
  3. 在端侧运行要求上，公司明确要求员工必须使用特定工具以规避检测，并**严厉警告：若在所用虚拟机上安装防病毒软件，将面临巨额罚款（warned of a heavy fine if the source installed antivirus software on the virtual machine）**。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Bastion Secure 向求职者提出愿意为其提供网络安全培训，称不仅要管理客户系统还要负责保护客户系统安全（以此作为发送攻防工具的借口）；同时明确警告，如果在工作使用的虚拟机上安装杀毒软件将处以高额罚款，并要求使用特定工具以规避安全检测。

#### 阶段 4：下发“真实客户”内网侦察任务并驱动 Carbanak / Lizar 后门实施勒索前置测绘

* **行为序列与强迫交互**：
  1. 进入第三阶段（“真实”任务阶段）后，Bastion Secure 向线人分配了首个“客户公司”供其操作，但在提供目标公司内网访问权限时**未附带任何法律授权文件或说明**（该初始访问权限高度疑似由 FIN7 通过钓鱼/社工获取或从暗网购得）。
  2. 公司要求线人运行脚本收集目标网络中的特定资产情报，包括：**域管理员（domain administrators）、域信任关系（domain trust relationships）、文件共享（file shares）、备份系统（backups）以及虚拟机管理程序（hypervisors）**，且任务重心高度聚焦于文件系统与备份，完全契合勒索软件攻击前的踩点与准备步骤。
  3. 随任务下发的工具套件包含伪装为 `"Command Manager"` 的程序（界面声明授权给 `"Checkpoint Software Inc"`，借此冒充合法安全厂商 Check Point Software Technologies Ltd.）以及一段经混淆的 PowerShell 脚本。
  4. 经安全团队逆向分析，`"Command Manager"` 实为 FIN7 专属 **Carbanak** 后门更新版客户端组件（用于采集受控主机信息并获取远程控制权），而混淆 PowerShell 脚本则负责启动 **Lizar/Tirion** 注入器与加载器，从 C&C 服务器周期性拉取 `.dll`、`.exe`、`.ps1` 模块并在目标网络执行回传，从而借助仅领月薪的不知情外包人员完成后续勒索攻击（如 REvil 或 Ryuk）的内网测绘与备份定位。
* **真实诱骗原话 / 界面文案**：

> **【伪装工具界面标识】**
> * 工具名称标识：`"Command Manager"`
> * 虚假授权声明：`"Checkpoint Software Inc"`（仿冒合法安全厂商 Check Point Software Technologies Ltd.）

---

### 真实样本静态逆向与代码对抗特征

* **仿冒官网代码遗留特征**：`bastionsecure.com` 网页源码直接扒取自合法安全厂商 Convergent Network Solutions Ltd.（`cnsgroup.co.uk`），页面源码中仍残留 CNS 官网首页电话号码、`@CNS_Security` Twitter 信息流链接及 `"CNS can provide a number of options for automated scans..."` 文本，同时部分子菜单返回俄语 HTTP 404 错误提示，暴露开发者为俄语人员。
* **伪装管理组件（Carbanak 客户端）**：名为 `"Command Manager"` 的可执行管理面板经功能分析确认为 FIN7 `Carbanak` 远控工具包的更新版客户端，用于在目标主机执行信息收集并维持远程控制，并伪造 `"Checkpoint Software Inc"` 授权字样实施厂商身份伪装。
* **混淆脚本与模块化加载器（Lizar/Tirion）**：工具包内含经过混淆处理的 PowerShell 脚本，运行后触发 `Lizar/Tirion` 注入器（injector）与主载荷（payload）；其加载器定期向 C&C 服务器请求指令，支持在受害主机内存中加载并执行 `.dll`、`.exe` 及 `.ps1` 格式的功能模块，并将执行结果回传至 C&C 服务器。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FIN7 Recruits Talent for Push into Ransomware (Bastion Secure) - Recorded Future](https://www.recordedfuture.com/blog/fin7-ransomware-bastion-secure)
