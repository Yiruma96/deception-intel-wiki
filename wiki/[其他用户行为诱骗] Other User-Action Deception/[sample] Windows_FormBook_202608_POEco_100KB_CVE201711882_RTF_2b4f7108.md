# [sample] Windows 2026-08 FormBook 100KB 采购订单 PO_Eco-26081018EA1.rtf（OLE 对象利用实样）

* **攻击类型**：其他用户行为诱骗 · B2B 采购订单 RTF 文档投递与无宏 OLE 对象触发（初始访问 / 执行 / 防御规避）
* **活跃时间与地区**：2026-08-11 首次捕获（MalwareBazaar 归档） · 面向外贸及 B2B 办公终端用户（原档案记录 2026 年 8–11 月同类 RTF 订单持续投递）；具体受害地区、发案数与涉案金额未披露
* **涉事软件与样本**：
  * **伪装载体**：原档案记录交付文件名 `PO_Eco-26081018EA1.rtf`（畸形化 RTF 文档，实测体积 `103,370` 字节即约 `100.9 KB`）
  * **恶意家族与边界说明**：情报归属 `FormBook (XLoader)`（原档案关联公式编辑器漏洞利用 `CVE-2017-11882`）；本地实样头部畸形化并在正文内嵌入 `\object`、`\objdata` 与 `\objupdate` 结构及高熵混淆字符块，静态层未解出明文 URL、`Equation` 串或家族文本标识
  * **SHA-256**：`2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8`（MD5：`568c201c533fa5b4f83de6eb9da991a0`；原始归档 ZIP SHA-256：`64fb26bd8a82ab00b46c32acee78dc03f59c616e73b6ddc0ad8c39dc5a1567ee`，MD5：`55f7630c0901a2b6bc78b4a5bc0dda00`，`24,275` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook_(XLoader)_2b4f71088b02_2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook_(XLoader)_2b4f71088b02ab41.rtf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：B2B 商业采购订单附件投递

* **行为序列与强迫交互**：
  1. 攻击者面向外贸业务员通过钓鱼邮件投递伪装为采购订单的 RTF 文档 `PO_Eco-26081018EA1.rtf`，利用日常商务单据核对习惯诱使收件人在办公软件中直接打开。
* **真实诱骗原话 / 界面文案**：

> **【B2B 采购订单诱饵文件名（原档案记录）】**
> * `"PO_Eco-26081018EA1.rtf"`（仿生态/外贸采购订单编号的 RTF 文档名称）

#### 阶段 2：畸形 RTF 绕过宏封锁与无交互窃密边界

* **行为序列与强迫交互**：
  1. 在未打补丁的旧版办公环境中打开文档后，畸形化的内嵌对象及自动更新结构无需依赖 VBA 宏即可触发载荷执行（情报关联 `FormBook` 挂钩浏览器表单与剪贴板持续窃密）；该文件自身不含交互式密码框界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与对抗机制（核验自本地实样 `2b4f7108...rtf`，`103,370` 字节）**：
  * **畸形容器与无宏执行（执行 / 防御规避）**：文件采用非标准 RTF 头部控制字与双回车截断结构，并填充大规模高熵混淆字符块；关键对象标记隐藏于文档中间偏移处，借 OLE 自动更新机制绕过仅面向 VBA 宏的管控策略。
* **防御缓解措施**：对邮件来源的畸形 RTF 头及包含嵌入对象自动更新控制字的文档实施拦截或安全转码；及时修补或禁用遗留办公公式编辑器组件，并在行为侧监控办公进程异常派生外部进程或内存注入。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8/](https://bazaar.abuse.ch/sample/2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8/)（来源池：`live_malwarebazaar`）
  * **SHA-256**：`2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8`（MD5：`568c201c533fa5b4f83de6eb9da991a0`；原始归档 ZIP SHA-256：`64fb26bd8a82ab00b46c32acee78dc03f59c616e73b6ddc0ad8c39dc5a1567ee`，MD5：`55f7630c0901a2b6bc78b4a5bc0dda00`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook_(XLoader)_2b4f71088b02_2b4f71088b02ab4123f286a9f59629e39044c8ab5f14b931cba1b49fe03f5aa8.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook_(XLoader)_2b4f71088b02ab41.rtf`
