# [事件] OSX.iWorm捆绑盗版Photoshop与Office安装向导骗取管理员密码感染一万七千台Mac并借Reddit寻址案

* **攻击类型**：高危权限诱导 · 盗版软件安装器捆绑提权与僵尸网络植入（`Mac.BackDoor.iWorm`）
* **活跃时间与地区**：2014 年 10 月披露 · 全球 · 已知感染逾 17,000 台 Mac 电脑
* **涉事软件与样本**：伪装盗版安装包涵盖 `Adobe Photoshop`、`Adobe Illustrator`、`Microsoft Office`、`Parallels`（Mac 版）；分发源为 The Pirate Bay 用户 `aceprog`；恶意家族 `Mac.BackDoor.iWorm`（iWorm）；寻址渠道为伪造的 Reddit `Minecraft` 讨论子版块及关联发帖账号；系统防御响应为 Apple `Xprotect` 特征库更新拦截

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. 攻击者通过 BT 资源站点 The Pirate Bay 下的账号 `aceprog` 发布热门付费软件的盗版安装资源，涉及 `Adobe Photoshop`、`Adobe Illustrator`、`Microsoft Office` 以及 `Parallels`（Mac 版）等高需求生产力与虚拟化工具。
  2. 寻求免费破解软件的 Mac 用户检索并下载上述伪造盗版安装包，触发后续本地安装流程。
* **真实诱骗原话 / 界面文案**：原文未披露资源发布页的具体标题及诱导下载文案。

#### 阶段 2：诱导进入与安装执行

* **行为序列与强迫交互**：
  1. 受害者打开从 The Pirate Bay 下载的伪造盗版软件安装包，进入常规安装交互流程。
  2. 伪造安装程序在界面中向受害者索要 macOS 系统管理员访问权限（Administrator Access），以“完成盗版软件安装”作为合理化借口。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 下载了来自 The Pirate Bay 用户 `"aceprog"` 发布的伪造盗版 `Adobe Photoshop`、`Adobe Illustrator`、`Microsoft Office` 及 `Parallels`（Mac 版）安装包的受害者，在安装过程中被要求提供系统管理员权限以安装软件（原文："Anybody who downloaded fake versions of Adobe Photoshop, Adobe Illustrator, Microsoft Office, and Parallels for Mac from a Pirate Bay user named 'aceprog' were asked for administrator access to install the pirated software."）。

#### 阶段 3：端内强迫交互与高危权限授予

* **行为序列与强迫交互**：
  1. 受害者在系统授权交互界面输入本机管理员凭据并批准访问请求。
  2. 获取管理员权限后，`Mac.BackDoor.iWorm` 恶意程序绕过普通用户权限边界，直接将自身持久驻留并安装到受害者的 Mac 系统中。
* **真实诱骗原话 / 界面文案**：原文未披露授权弹窗的逐字提示文本。

#### 阶段 4：C2 寻址、远控接管与阻断收尾

* **行为序列与强迫交互**：
  1. `Mac.BackDoor.iWorm` 在被感染的 Mac 上线后，不直接连接硬编码固定域名，而是主动访问 Reddit 平台检索一个专门伪造的电子游戏 `Minecraft` 讨论子版块（Subreddit）。
  2. 恶意程序从该伪造讨论版块内的帖子或链接中提取攻击者控制的命令与控制（C2）服务器地址，由此将逾 17,000 台受感染 Mac 编织为僵尸网络，使攻击者具备远程控制主机以发送垃圾邮件、攻击瘫痪网站或进行比特币挖矿的能力（报道披露尚无证据表明攻击者在被发现前已实际动用该僵尸网络发起攻击）。
  3. 俄罗斯安全机构 Doctor Web（Dr. Web）公开披露该恶意软件后，Reddit 方面关闭了攻击者用于发布 C2 服务器链接的账号并封禁了该伪造 `Minecraft` 子版块以切断指令通道；随后 Apple 也更新了 macOS 内置防病毒机制 `Xprotect`，将 `iWorm` 列入阻断清单。
* **真实诱骗原话 / 界面文案**：原文未披露阶段 4 具体界面诱骗文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apple and Reddit Shut Down the iWorm Mac Botnet Spread via Pirated Software Installers](https://www.businessinsider.com/apple-and-reddit-shut-down-the-iworm-virus-2014-10)
