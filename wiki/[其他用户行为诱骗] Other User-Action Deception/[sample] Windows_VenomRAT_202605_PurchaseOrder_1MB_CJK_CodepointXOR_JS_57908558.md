# [sample] Windows 2026-05 VenomRAT 采购订单 Purchase_Order.js（1.07MB 多语变更日志噪声 + 汉字码点异或加载器实样 · 57908558）

* **攻击类型**：其他用户行为诱骗（恶意脚本附件投递与多语注释/码点异或静态逃逸 / Initial Access / Defense Evasion）
* **活跃时间与地区**：2026-05-13 首次捕获（MalwareBazaar 归档，来源池 `live_malwarebazaar`；原档案关联同系 4 月变种 `d7de7d85`） · 面向企业采购与商务 Windows 终端；具体受害地区、感染量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **样本载体与编码**：原始交付名 `Purchase_Order_75957356511.js`（UTF-16LE 带 `FF FE` BOM 明文 JScript，实测 `1,102,894` 字节、`1,081` 行，无代码签名；外层归档 ZIP SHA-256：`3b953165a68ced1419d525aaf382e9f83777372c5d85324a47341d3ce7d8192c`）
  * **恶意家族归属**：`VenomRAT`（依据原档案与 MalwareBazaar 情报归属；注：本地单跳样本字节层面仅见混淆加载骨架与环境校验逻辑，未直接暴露家族名称、明文 URL 或密码输入框）
  * **静态混淆与调用特征**：嵌入中/日/印地/阿四语前端更新日志伪装注释（如 `// ▪ 2024-03-14 数据导出功能已完成`、`// ◇ 2023-05-12 अद्यतन आवश्यक`、`// 品質保証チーム確認済み`、`Watanabe Mei` 等），结合汉字 Unicode 码点偏移异或解码（偏移量 `31177` 等）动态实例化宿主 COM 对象并调用 `ExpandEnvironmentStrings` 与隐藏窗口 `Run`
  * **SHA-256**：`579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VenomRAT_579085581348_579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VenomRAT_579085581348296a.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以采购订单附件投递多语注释伪装的 JScript 脚本

* **行为序列与强迫交互**：
  1. 攻击者以 B2B 采购订单为主题投递 `.js` 附件 `Purchase_Order_75957356511.js`（约 1.05 MiB / 1.07 MB），利用常见单据编号命名诱导业务人员在 Windows 桌面双击打开。
  2. 脚本采用 UTF-16LE 编码并在全篇掺入伪造的国际化前端项目变更日志注释，掩盖真实执行流并稀释静态检测特征。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档案记录样本以采购订单附件名 `"Purchase_Order_75957356511.js"` 投递诱饵；脚本内部不包含弹窗、登录框或面向受害者的交互界面文案。

#### 阶段 2：双击触发 `wscript.exe` 解析与汉字码点异或动态解析

* **行为序列与强迫交互**：
  1. 受害者双击运行脚本后，`wscript.exe` 自动跳过全部多语种注释噪声并进入混淆加载逻辑。
  2. 脚本对预设的非 ASCII 汉字字符串执行固定码点偏移（如 `31177`）与异或变换，动态还原敏感宿主对象类名及成员属性，消除源码中 `ActiveXObject` 等明文关键标识。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：环境属性检测与隐匿窗口链式调度

* **行为序列与强迫交互**：
  1. 解码获得的宿主壳对象调用 `ExpandEnvironmentStrings` 读取系统环境变量，在特定分支通过隐匿窗口模式（`Run(..., 0, false)`）继续拉起后续加载流程。
  2. 静态分析边界说明：本地可见字节完整呈现 UTF-16LE 编码、汉字码点异或骨架及宿主环境变量调用链，未发现明文外联 URL，二阶段实际载荷需在隔离环境中动态解密捕获。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：情报归属的 `VenomRAT` 凭据窃密与 HVNC 远控

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归属，加载器展开的 `VenomRAT` 载荷在目标终端建立持久化会话，实施浏览器凭据窃取、键盘记录及 HVNC 隐蔽远控操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UTF-16LE 编码、多语种变更日志噪声与汉字码点偏移混淆架构（提取自本地实样 `57908558...js`，`1,102,894` 字节）**：
  * **核心对抗原理**：利用 UTF-16LE 双字节编码与伪装为跨国前端工程的多语注释（中文、日文、印地语、阿拉伯语）规避基于常规 UTF-8 正则与语义分类器的初筛；同时借汉字码点偏移异或动态索引全局 `this[...]` 构造 COM 对象，彻底隐藏 `ActiveXObject` 与 `WScript.Shell` 字面量。

```text
Encoding & Size : UTF-16LE with BOM (FF FE) | 1,102,894 bytes | 1,081 lines
Decoy Comments  : Fake multilingual frontend changelogs (CN/JP/HI/AR, e.g. "数据导出功能已完成")
String Obfusc.  : CJK codepoint offset (31177 / 0x79C9) + key-based XOR -> dynamic this[...] lookup
Host API Chain  : ExpandEnvironmentStrings() + hidden-window Run(..., 0, false); no plaintext URL
```

* **防御缓解**：端侧脚本门控应在规范化 UTF-16 文本并剥离注释后，对包含高频非 ASCII 码点差值异或循环及动态 `this[...]` 对象实例化的 `.js` 附件实施拦截，并限制邮件或浏览器下载目录中的脚本关联 `wscript.exe` 直接执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案及本地实样 `VenomRAT_579085581348296a.js` 静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e/](https://bazaar.abuse.ch/sample/579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e/)（来源池：`live_malwarebazaar`；原档案记录交付名 `Purchase_Order_75957356511.js`）
  * **SHA-256**：`579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e`（加密归档 ZIP SHA-256：`3b953165a68ced1419d525aaf382e9f83777372c5d85324a47341d3ce7d8192c`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VenomRAT_579085581348_579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VenomRAT_579085581348296a.js`
  * **关联本地历史归档路径**：[579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/579085581348296a/579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.js)；[579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/579085581348296ae88419296edc6a8e91acf4463c7994112b5c3f7f3653710e.zip)
