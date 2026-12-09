# [sample] APT 2026-05 朝鲜 Kimsuky 冒充金融情报机构诱饵 BN_FIU_2026.chm（15.8 KB 精简 ITSF 帮助文件实样）

* **攻击类型**：APT 鱼叉式钓鱼（Spearphishing）· 金融监管合规主题编译帮助文件（`.chm`）诱饵投递
* **活跃时间与地区**：2026-05-30 首次捕获 · 关联朝鲜威胁组织对韩国、东亚及国际金融监管/反洗钱与智库相关目标的定向情报行动（原文未披露具体受害机构数量、感染规模或地区明细）
* **涉事软件与样本**：伪装主题为 **FIU（Financial Intelligence Unit，金融情报/反洗钱机构）2026 年度合规核查文件**；原始样本 `BN_FIU_2026.chm`（`15,888` B，家族归类 `Kimsuky-FIU-CHM`，情报标签 `chm, Kimsuky`）；同源 15–16 KB CHM 兵器库对照样本包括 `Review.chm`（`15,686` B）与 `Condor_API-1.chm`（`16,311` B）；利用 Windows 系统帮助查看器 `hh.exe` 解析执行；SHA-256 为 `bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653`；本地样本总库路径为 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-FIU-CHM_bc0fe921f3da_bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-FIU-CHM_bc0fe921f3dae89d.chm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：金融合规名义接触与鱼叉投递

* **行为序列与强迫交互**：
  1. 攻击者以 **FIU（Financial Intelligence Unit，金融情报/反洗钱机构）2026 年度合规核查** 为主题，构造文件名具有官方合规通知特征的武器化编译帮助文件 `BN_FIU_2026.chm`（`15,888` 字节）。
  2. 样本通过鱼叉钓鱼渠道投递至金融或合规从业者终端，借助权威监管机构名义与年度合规核查紧迫感降低收件人戒心（原档案未披露邮件发件人地址与正文完整文本）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导双击调用系统 `hh.exe` 打开帮助容器

* **行为序列与强迫交互**：
  1. 受害者接收到 `BN_FIU_2026.chm` 附件后，误以为是正常的金融监管合规说明或核查资料而双击打开。
  2. Windows 系统默认调用受信任的 HTML Help 可执行程序 `hh.exe` 加载该 `ITSF` 格式帮助文件容器（静态容器内可识别出 `wallet.hhc` 与 `wallet.hhk` 条目名，指向金融/钱包类目录与索引结构）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：容器内脚本触发与信息收集载荷拉取（基于同类行动推断边界）

* **行为序列与强迫交互**：
  1. 按原档案对朝鲜 Kimsuky 同类 CHM 攻击链的归因研判，当 `hh.exe` 解析并渲染 CHM 内嵌页面时，意图通过隐蔽 ActiveX/脚本机制触发后续命令执行，进而拉取 Kimsuky 信息收集载荷。
  2. 需明确静态实证边界：由于本样本正文段采用 `LZX` 压缩封装，静态字节层面仅可证实 `ITSF` 容器结构与 `wallet.hhc` / `wallet.hhk` 内部条目名，未在静态明文中直接检出 Shortcut 控件定义、具体命令或外连 URL，实际执行链需依赖解包正文或运行期动态观测确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件格式与容器指纹**：Windows Compiled HTML Help（`.chm`），文件大小 `15,888` 字节，文件头为标准 `ITSF` 魔数 `0x49545346`（ASCII `ITSF`）。
* **跨目标标准化生成指纹**：该样本与面向学术审稿目标的 `Review.chm`（`15,686` 字节，SHA-256 `0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4`）以及技术接口主题样本 `Condor_API-1.chm`（`16,311` 字节）体积高度收敛于 `15–16 KB` 区间，体现出攻击者在 2026 年使用统一 CHM 打包模板跨金融反洗钱与智库目标群批产诱饵的特征。
* **可打印字符与内部目录结构**：样本整体 `printable_ratio` 为 `0.161`，绝大多数内容处于 `ITSF` / `LZX` 压缩存储段内。静态提取的容器元数据仅暴露 `wallet.hhc`（HTML Help 目录文件）与 `wallet.hhk`（HTML Help 索引文件）两个内部条目名，未直接暴露明文下载 URL 或远控指令。
* **关联父事件档案**：`wiki/[APT攻击] APT Campaigns/[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原文未附外部网页报告链接（本档案为单包样本静态实证记录，关联父事件见同目录 `[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[MalwareBazaar（SHA-256：bc0fe921）](https://bazaar.abuse.ch/sample/bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653/)
  * 完整 SHA-256：`bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-FIU-CHM_bc0fe921f3da_bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-FIU-CHM_bc0fe921f3dae89d.chm`
