# [事件] Snowflake云数仓遭UNC5537利用窃密木马历史凭证批量入侵165家机构勒索

* **攻击类型**：历史窃密凭据滥用（Credential Abuse）与云数据仓库批量窃密勒索
* **活跃时间与地区**：历史凭据窃取感染可追溯至 2020 年 11 月；Mandiant 于 2024 年 4 月介入首起响应、2024 年 5 月 22 日启动受害者通报、2024 年 6 月 11 日（6 月 17 日更新）公开披露 · 波及全球约 165 家潜在暴露组织 · 至少 79.7% 的被滥用账号存在前期窃密木马历史暴露记录，累计识别数百条暴露的 Snowflake 客户凭据
* **涉事软件与样本**：威胁集群 `UNC5537`（受经济利益驱动，评估主要成员位于北美并与土耳其一名协作者联动）；目标平台为 Snowflake 云数仓（Web 控制台 `Snowflake UI / Snowsight` 及命令行工具 `SnowSQL`）；历史凭据来源涵盖 `VIDAR`、`RISEPRO`、`REDLINE`、`RACOON STEALER`、`LUMMA`、`METASTEALER`；攻击侧使用客户端工具 `FROSTBITE`（内部命名 `rapeflake`，含基于 .NET 与 Java JDBC 驱动的变体）及公开数据库工具 `DBeaver Ultimate`（`DBeaver_DBeaverUltimate`）；观测到的连接标识还包括 `Go 1.1.5`、`JDBC 3.13.30`、`JDBC 3.15.0`、`PythonConnector 2.7.6`、`PythonConnector 3.10.1`、`SnowSQL 1.2.32`、`Snowsight AI`；访问与外传基础设施包括 `Mullvad` 与 `Private Internet Access (PIA)` 商业 VPN、摩尔多瓦主机商 `ALEXHOST SRL (AS200019)`、多家国际 VPS 与云存储 `MEGA`（日志示例 IP：`45.27.26.205`、`37.19.210.21`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：个人与外包终端感染窃密木马导致凭据沉淀

* **行为序列与强迫交互**：
  1. 企业员工或第三方外包承包商在同时用于游戏、下载盗版或木马化软件的个人及非受管笔记本电脑上，早自 2020 年 11 月起先后感染 `VIDAR`、`REDLINE`、`LUMMA` 等窃密木马。
  2. 终端上保存的 Snowflake 客户租户账户名与密码随窃密日志外泄至地下网络犯罪生态（免费流通或公开售卖）；由于部分外包设备兼具多个客户环境的高权限访问能力且涉事凭据长期未轮换（部分长达 4 年仍有效），高价值入口持续暴露。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（指出最初感染源自个人或承包商终端下载木马化软件及盗版应用）。

#### 阶段 2：聚合历史凭据并经商业 VPN 直连无防护租户

* **行为序列与强迫交互**：
  1. UNC5537 从多个公开与地下窃密日志渠道系统性搜集并筛选包含 Snowflake 租户的账户凭据。
  2. 攻击者通过 Mullvad 或 PIA 等商业 VPN 出口 IP，直接借助 Snowsight Web 控制台、SnowSQL 或 DBeaver Ultimate 登录目标 Snowflake 实例；由于受影响租户既未启用多因素认证（MFA），也未配置基于可信网络位置的 IP 白名单，仅凭历史用户名和密码即可成功鉴权（Mandiant 调查未发现 Snowflake 自身企业环境遭入侵的证据）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（属直接复用历史有效凭据的未授权登录）。

#### 阶段 3：自动化工具枚举账号权限与数仓表结构

* **行为序列与强迫交互**：
  1. 成功接入后，UNC5537 运行自研侦察工具 `FROSTBITE`（日志应用名为 `rapeflake`）及 `DBeaver Ultimate` 对目标租户进行信息摸排。
  2. 攻击者查询当前会话用户、角色权限、来源 IP、会话 ID 与所属组织名称，并利用数据库列举命令遍历所有数据库与核心数据表结构，筛选高敏感度数据资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：暂存压缩导出数据并实施勒索兜售

* **行为序列与强迫交互**：
  1. 针对选定目标数据表，UNC5537 在 Snowflake 环境内建立临时暂存区（Temporary Stage），将表数据导出为 CSV 文件并以 GZIP 压缩以缩减传输体积，随后下载至 `ALEXHOST SRL` 等海外 VPS 及 `MEGA` 云端存储（临时 Stage 在会话结束后自动删除）。
  2. 数据窃取完成后，UNC5537 直接向多家受害企业发起勒索敲诈，并在知名网络犯罪论坛公开叫卖被盗客户数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **自研工具与客户端日志指纹**：Mandiant 在 Snowflake 审计日志中捕获到自研工具 `FROSTBITE`（内部命名 `rapeflake`）及其在 macOS（`Darwin` / `macOS-13.6.7-arm64-arm-64bit`）配合 `PythonConnector 3.10.1`、以及在 `Windows Server 2022` 配合 `DBeaver_DBeaverUltimate`（`JDBC 3.13.30`）运行时的客户端环境元数据，同时观测到其具备基于 .NET 与 Java 驱动的不同实现版本。
* **标准化数仓数据导出流水线**：攻击者在各受害租户内高度复用一致的原生 SQL 操作流程——先列举数据库与表目录及既有 Stage，再创建会话级临时 Stage，配合分片参数与 GZIP 压缩将全表数据转存为 CSV 文件，最终拉取至攻击者本地路径，借云数仓原生高吞吐能力完成大规模离线搬迁。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mandiant / Google Cloud: UNC5537 Targets Snowflake Customer Instances](https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion)
