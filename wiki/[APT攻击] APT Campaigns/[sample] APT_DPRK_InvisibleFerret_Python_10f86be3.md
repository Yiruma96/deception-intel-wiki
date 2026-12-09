# [sample] 朝鲜 Contagious Interview 二阶段 Python 窃密后门（InvisibleFerret.py / 10f86be3）

* **攻击类型**：APT 定向社会工程学投毒 / 跨平台二阶段 Python 窃密后门（假招聘面试投递 + 宿主指纹与钱包/文档收割）
* **活跃时间与地区**：活跃时间未在样本元数据中披露（关联 Unit 42 追踪的朝鲜 `Contagious Interview` 行动）；主要面向软件开发者与区块链/加密行业从业者，载荷本身具备跨平台特性（关联 macOS 假面试投递链）；未披露具体感染量与涉案金额。
* **涉事软件与样本**：
  * 诱饵载体与前置加载器：假招聘编程测试代码仓库及前置加载器 `BeaverTail`
  * 核心二阶段载荷：`InvisibleFerret/InvisibleFerret.py`（明文 Python 脚本源码，`25,561` 字节，跨平台，无原生二进制签名）
  * 恶意家族：`InvisibleFerret-DPRK`
  * 原档案记录指标与网络地址：活动编号 `sType="5346"`、IP 地理定位接口 `ip-api[.]com/json`、定向钱包（`electrum`、`metamask`）与文档关键词过滤表
  * 样本哈希：主载荷 SHA-256 `10f86be3e564f2e463e45420eb5f9fbdb14f7427eac665cd9cc7901efbc4cc59`；归档包 `InvisibleFerret.zip` SHA-256 `ba20984afb21de23be657c37e3224cf9222821b4cbadbbaca33c9bb4182d6393`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/InvisibleFerret-DPRK_10f86be3e564_InvisibleFerret.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/InvisibleFerret-DPRK_10f86be3e564f2e4.py`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假招聘面试诱饵接触

* **行为序列与强迫交互**：
  1. 攻击者以技术岗位招聘面试或在线编程能力测试为名义，向目标开发者投放包含恶意代码的测试工程仓库。
  2. 社会工程学诱导与前端交互均发生在前置假面试投递环节（关联母事件 `Contagious Interview` / `BeaverTail` 投递链）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：前置加载与二阶段 Python 载荷落地

* **行为序列与强迫交互**：
  1. 受害者克隆并在本地运行假面试测试工程后，前置载荷 `BeaverTail` 在终端悄然执行。
  2. 前置加载器拉取并释放二阶段跨平台 Python 窃密脚本 `InvisibleFerret.py`，由本地 Python 环境静默执行，无需任何前端图形界面或权限确认窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：宿主指纹采集与地理位置识别

* **行为序列与强迫交互**：
  1. 据原档案技术记录，二阶段脚本运行后初始化 `class System` 采集宿主机基础环境信息，并附带 `sType="5346"` 活动编号用于行动归类。
  2. 脚本向 `ip-api[.]com/json` 发起请求，获取受害终端的公网 IP 与地理位置信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：浏览器凭据、加密钱包与敏感文档收割

* **行为序列与强迫交互**：
  1. 据原档案技术记录，脚本在主机内定向扫描浏览器保存的账号凭据与 `electrum`、`metamask` 加密货币钱包数据。
  2. 同时按预设关键词与文档扩展名列表 `['password','account','.xls','.xlsx','.doc','.docx','.rtf']` 递归检索办公表格与含敏感凭据的文档并实施窃取外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脚本形态与文件魔数**：本地实体 `InvisibleFerret.py` 为 `25,561` 字节的纯文本 Python 源码，文件头魔数 `0a696d706f727420`（解码为 `\nimport `），未经过商用加壳或全文件加密，不依赖平台特定 Mach-O/PE 可执行头，具备天然跨平台运行能力。
* **原档案记录的关键代码与采集逻辑**：
  * 宿主指纹与活动标记：`class System` 宿主信息采集类、`sType="5346"` 活动编号
  * 地理定位接口：`ip-api[.]com/json`
  * 定向敏感资产与文件过滤清单：针对 `electrum`/`metamask` 钱包与浏览器凭据目录，以及文件过滤数组 `['password','account','.xls','.xlsx','.doc','.docx','.rtf']`
* **静态校验边界说明**：本地磁盘元数据核验已确认文件扩展名（`.py`）、体积（`25,561` 字节）、SHA-256 哈希与明文 `\nimport ` 文件头；上述内部类名、活动编号与过滤列表源自原样本技术分析记录。由于载荷自身属于二阶段静默窃密脚本，其前端诱骗链条完全继承自前置 `BeaverTail` 假面试投递阶段。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本档案基于 Objective-See 本地样本归档与原样本技术记录整理；关联母事件档案为 `[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md`）。
* **真实下载样本**：
  * 主载荷 SHA-256：`10f86be3e564f2e463e45420eb5f9fbdb14f7427eac665cd9cc7901efbc4cc59`（`InvisibleFerret/InvisibleFerret.py`）
  * 归档包 SHA-256：`ba20984afb21de23be657c37e3224cf9222821b4cbadbbaca33c9bb4182d6393`（`InvisibleFerret.zip`）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/InvisibleFerret-DPRK_10f86be3e564_InvisibleFerret.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/InvisibleFerret-DPRK_10f86be3e564f2e4.py`（另存解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/10f86be3e564f2e4/InvisibleFerret.py`）
