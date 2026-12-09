# [sample] Windows_202612_AgentTesla_UrgentLPO_ForgedUnity6Header_226KB_JS_c209e8b8（2026-12 紧急采购单主题 DEC URGENT LPO.js：伪造 Unity 6 商业引擎版权头反检测加载器实样）

* **攻击类型**：其他用户行为诱骗（采购单主题脚本投递与商业引擎版权头伪装 · Execution / Defense Evasion） · 通过年末紧急采购订单文件名诱骗双击运行，并在脚本首部伪造 Unity 6 商业游戏引擎版权声明与序列化注释掩护内嵌编码载荷
* **活跃时间与地区**：2026-12-05 首次捕获（MalwareBazaar 归档） · 面向企业外贸与采购财务主题场景；具体受害地区、感染数量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原始交付文件名 `DEC URGENT LPO.js`（Windows JScript 明文脚本，实测体积 `226,040` 字节，共 `1,479` 行，无数字签名；文件首部伪造 `// unity scene serialization // copyright (c) unity technologies // v6000.0.725` 商业引擎注释）
  * **恶意家族与归类**：情报归档标签 `AgentTesla, js`（`AgentTesla-ForgedUnity-JS`）；本地可见字节仅含伪装骨架与编码载荷数组，不含网页登录表单或密码输入弹窗
  * **网络与结构边界**：可见字节中未出现明文 URL、域名或 C2 地址；主体采用 `96` 字符分块辅助函数与自定义流解密框架包装编码字符串数组，末尾由自执行闭包触发
  * **SHA-256**：`c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d`（加密归档 ZIP SHA-256：`a088d3de7bd3147b5f2b546b7a24e3d1894724f9cf45d1b3fd5d2088ebb9edb9`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla-ForgedUnity-JS_c209e8b877de_c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla-ForgedUnity-JS_c209e8b877de11e5.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：紧急采购单命名投递与 Unity 6 版权头伪装

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar 情报归档，攻击者将恶意加载器封装为 `DEC URGENT LPO.js`（12 月紧急本地采购订单）进行投递，制造业务紧迫感诱导收件人双击打开。
  2. 脚本开头刻意插入 Unity Technologies 的商业引擎序列化与版权注释，并搭配 `Datamodel helper` 等开发术语及正常英文辅助函数命名，误导基于文本头部特征或版权关键词的白名单模型。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或对话诱骗话术（脚本自身无窗口或密码输入交互框），诱骗文案仅见于情报归档记录的原始交付文件名。

> **【伪装投递文件名（情报归档元数据）】**
> * `"DEC URGENT LPO.js"`（英语：“12 月紧急本地采购订单 .js”）

#### 阶段 2：WSH 宿主执行与编码载荷流解码

* **行为序列与强迫交互**：
  1. 双击触发后，Windows Script Host（`wscript.exe`）执行脚本尾部的自调用匿名函数入口 `pool556()`。
  2. 执行流先经由良性外观的辅助函数（如 `trace167`、`loadFlip` 等）与编码数据数组，随后利用内置自定义解密与拼接例程还原隐藏参数并驱动下游执行链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：下游窃密木马展开与静态分析边界

* **行为序列与强迫交互**：
  1. 根据原档案归档情报，解码还原后的下一阶段载荷指向 `AgentTesla` 信息窃密木马，用于采集终端浏览器、邮件客户端及 FTP 凭据。
  2. 静态分析边界说明：本地 `226,040` 字节 `.js` 实样中仅可见伪造版权头、混淆数组与解码骨架，未包含明文 LPO 诱饵字串、C2 URL 或直接窃密 API，完整窃密与外联行为需在运行期解码后核实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪造 Unity 6 商业引擎注释头锚点（核验自本地实样 `c209e8b8...js` 第 1–6 行）**：
  * 脚本文件首部直接植入商业游戏引擎版权声明以掩盖恶意意图，随后紧接大量语义化命名的辅助与解码函数（仅列出非功能性头部注释锚点）：
```javascript
// unity scene serialization
// copyright (c) unity technologies
// v6000.0.725
// Type registration
// Import routine
// Datamodel helper
```
* **架构原理与防御缓解措施**：
  * **架构原理（Execution / Defense Evasion）**：与同期捕获的伪造开源许可头样本（`6af36c2e`）形成同类模板化对抗，利用知名商业/开源软件版权头作为前置诱饵特征，配合分块拼接与高密度编码数组隐藏真实控制流。
  * **防御缓解措施**：静态检测与邮件网关不应信任脚本首部版权或开源协议注释，应直接对 `.js` 附件中的自执行入口、大段编码字符串数组及动态宿主调用实施剥离注释后的综合评分，终端侧限制未签名 `.js` 关联 `wscript.exe` 运行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原有样本档案及本地实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d/](https://bazaar.abuse.ch/sample/c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d/)
  * **SHA-256**：`c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d`（加密归档 ZIP SHA-256：`a088d3de7bd3147b5f2b546b7a24e3d1894724f9cf45d1b3fd5d2088ebb9edb9`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla-ForgedUnity-JS_c209e8b877de_c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla-ForgedUnity-JS_c209e8b877de11e5.js`
  * **关联本地历史归档路径**：[c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c209e8b877de11e5/c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.js)；[c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c209e8b877de11e5b5a773c2428a1417a877c33326e47c71bdea140bb4e3fe1d.zip)
