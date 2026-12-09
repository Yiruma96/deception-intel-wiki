# [APT] 日本DMM Bitcoin三亿美元失窃案朝鲜TraderTraitor借LinkedIn假招聘渗透

* **攻击类型**：APT 定向社工诱骗与供应链渗透（LinkedIn 假猎头诱骗运行 GitHub 恶意 Python 面试测试脚本 → 窃取会话 Cookie 侵入通信系统篡改出金请求）
* **活跃时间与地区**：2024 年 3 月下旬（社工接触与初始渗透）→ 2024 年 5 月中下旬（Cookie 劫持、通信系统潜入与盗币），2024 年 12 月 23 日由美国联邦调查局（FBI）、美国国防部网络犯罪中心（DC3）与日本警察厅（NPA）联合公开归因 · 日本（日本企业级加密钱包软件公司 Ginco 及加密资产交易平台 DMM / Bitcoin.DMM.com） · 失窃 4,502.9 BTC，案发时市值约 3.08 亿美元。
* **涉事软件与样本**：归因威胁组织为朝鲜网络行动者 **TraderTraitor**（亦被安全厂商追踪为 **Jade Sleet**、**UNC4899**、**Slow Pisces**）；社工引流平台为 **LinkedIn**；载荷载体为托管在 **GitHub** 页面上的恶意 Python 脚本（伪装为入职前技术测试 / pre-employment test）；被利用系统与组件包括受害员工个人 GitHub 页面、浏览器会话 Cookie、日本企业钱包软件商 **Ginco** 的钱包管理系统（wallet management system）及其未加密通信系统（unencrypted communications system）；最终资金去向为 TraderTraitor 控制钱包。原文未披露涉案恶意样本哈希或具体 GitHub 仓库路径。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：LinkedIn 冒充招聘官定向接触核心运维人员

* **行为序列与强迫交互**：
  1. 朝鲜 TraderTraitor 行动者通常同时针对同一目标公司的多名员工实施定向社交工程渗透。
  2. 2024 年 3 月下旬，一名朝鲜网络行动者在职业社交平台 LinkedIn 上冒充招聘人员（recruiter），主动联系日本企业级加密货币钱包软件公司 Ginco 的一名员工。
  3. 该目标员工在日常工作中拥有 Ginco 钱包管理系统的访问权限，因而成为攻击者突破上游钱包软件供应链的关键跳板。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 朝鲜网络行动者在 LinkedIn 上冒充招聘官接触 Ginco 目标员工，并以完成“入职前技术测试”（"under the guise of a pre-employment test"）为由诱导对方访问指定 GitHub 代码页面。

#### 阶段 2：投递托管于 GitHub 的恶意 Python 面试测试脚本

* **行为序列与强迫交互**：
  1. 攻击者向该 Ginco 员工发送了一个 URL 链接，指向托管在 GitHub 页面上的恶意 Python 脚本，并将其伪装为入职前技术测试任务（pre-employment test）。
  2. 受害员工按要求将这段恶意 Python 代码复制至自己的个人 GitHub 页面并执行相关代码，其设备随后遭到攻陷（subsequently compromised）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：窃取会话 Cookie 冒充员工侵入未加密通信系统

* **行为序列与强迫交互**：
  1. 2024 年 5 月中旬之后，TraderTraitor 行动者利用从受控设备窃取的浏览器会话 Cookie 信息（session cookie information），冒充该名被攻陷的 Ginco 员工身份。
  2. 攻击者凭借窃得的会话凭证成功接入 Ginco 内部使用的未加密通信系统（unencrypted communications system），获得接触并干预交易审批流程的隐蔽通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：篡改 DMM 合法出金交易请求并盗走 4,502.9 BTC

* **行为序列与强迫交互**：
  1. 2024 年 5 月下旬，TraderTraitor 行动者利用在 Ginco 通信系统中的访问权限，极可能（likely）直接操纵并篡改了一名 DMM 员工发起的合法交易请求（legitimate transaction request）。
  2. 此次交易篡改导致日本加密货币公司 DMM（Bitcoin.DMM.com）损失 4,502.9 枚比特币（BTC），按案发时市场价值计算达 3.08 亿美元。
  3. 被盗加密资产随后被转移至 TraderTraitor 控制的钱包地址完成收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FBI Press Release: TraderTraitor Responsible for $308M Theft from DMM Bitcoin](https://www.fbi.gov/news/press-releases/fbi-dc3-and-npa-identification-of-north-korean-cyber-actors-tracked-as-tradertraitor-responsible-for-theft-of-308-million-from-bitcoindmmcom)
