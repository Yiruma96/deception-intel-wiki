# [sample] Windows_RemcosRAT_202612_ApprovalJS_4MB_14Script_UnicodeBloat_9773d36a（2026-12 审批附件 approval.js：多语种 Unicode 注释与混合文本编码膨胀实样）

* **攻击类型**：其他用户行为诱骗（Initial Access / Execution / Defense Evasion） · 企业审批文档伪装投递与多语种 Unicode 编码混淆 JScript 加载器
* **活跃时间与地区**：2026-12-05 首次捕获（MalwareBazaar 归档，标签 `RemcosRAT`） · 面向企业办公与审批环节的 Windows 终端；具体波及国家、感染数量与涉案金额未披露
* **涉事软件与样本**：
  * **记录交付文件名与体积**：`approval.js`（UTF-8 纯文本 JScript 脚本，实测体积 `4,112,594` 字节，约 `3.92 MiB` / `4.11 MB`；加密归档 ZIP 体积 `1,677,495` 字节）
  * **恶意家族标注**：`RemcosRAT`（注：家族归属与交付文件名源自原档案及 MalwareBazaar 标签；外层实样不含假密码输入框或明文外联 URL）
  * **混淆与执行特征**：内嵌 `77` 段混排 `13` 种非拉丁文字区块（亚美尼亚文、汉字、西里尔文、埃塞俄比亚文、格鲁吉亚文、希腊文、韩文、希伯来文、高棉文、缅甸文、泰米尔文、藏文、柏柏尔提非纳文）及拉丁词条的 `/* ... */` 干扰注释（约 `17.8 KB`），主体约 `4.09 MB` 为非拉丁字符编码字符串累加体（`lmeNnXWNpndYmnezgRpR_AAKAK`），结合 `MSXML2.DOMDocument.3.0`、`ADODB.Stream`、`Scripting.FileSystemObject`、`WScript.Shell` 与 `Shell.Application` 完成解码与执行
  * **样本 SHA-256**：`9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26`（加密归档 ZIP SHA-256：`1e615c2a0af6f3a6c927ea3e5ee53d7d522b71e6f5240eca119cdd3ba8a5d039`）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT_9773d36ac595_9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT_9773d36ac595c8e0.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：企业审批附件命名伪装投递

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者将脚本伪装为日常办公审批文件 `approval.js`，诱导企业主管或财务人员双击交由 Windows Script Host（`wscript.exe`）执行。
  2. 文件内部不含任何假登录框、网页表单或用户交互弹窗。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"approval.js"`（英语：“审批文件.js”）

#### 阶段 2：多语种 Unicode 注释干扰与巨型编码串体积膨胀

* **行为序列与强迫交互**：
  1. 脚本首尾及内部穿插 `77` 段混排十余种罕见文字区块的随机词汇注释（约 `17.8 KB`），用于干扰依赖词频或分词器的静态文本检测。
  2. 更核心的膨胀源自长达 `4.09 MB`（`2,771` 行非注释代码）的亚美尼亚/希伯来/阿拉伯字符编码字符串拼接体，借跨语种 Unicode 字符显著放大文件体积与分词成本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的诱骗话术。

#### 阶段 3：DOM 节点解码、落盘释放与远控植入

* **行为序列与强迫交互**：
  1. 运行期脚本调用解码函数将庞大的非拉丁编码串还原为字节流，并利用 `MSXML2.DOMDocument.3.0` 与 `ADODB.Stream` 将二进制数据转码写入磁盘，随后经 `WScript.Shell` / `Shell.Application` 触发执行并调用 `WScript.Quit()` 退出宿主脚本。
  2. 依据原档案与 MalwareBazaar 家族标签，二阶段载荷用于部署 `RemcosRAT` 远控木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多语种混淆注释与非拉丁编码主体结构（提取自本地实样静态核验）**：
  * **结构分解**：全文件 `4,112,594` 字节中，`/* ... */` 注释占 `17,754` 字节（约 `0.43%`），其余 `4,094,658` 字节（约 `99.57%`）为编码字符串累加体及控制混淆代码；以下仅展示头部多语种干扰注释样本（主体解码与 COM 调用逻辑已省略）：

```text
/* 悲剧 시스템 ⴰⵎⵓⵛⵛⵓ 量子计算 Сервер ⴰⵎⵓⵛⵛⵓ 철학 ⴰⵏⴰⵥⵓⵕ 臥薪嘗胆 காற்று */
...（共 77 段跨 13 种非拉丁文字区块注释 + 约 4.09 MB 编码字符串累加体已省略）...
```

  * **对抗原理与防御缓解措施**：样本通过“冷门多语系 Unicode 词汇注释 + 4 MB 级非拉丁编码串累加 + 十六进制属性访问混淆”制造极高正则回溯与分词开销，绕过轻量化静态规则与大小受限扫描引擎。防御侧应在静态流水线预先剥离注释与超长无意义编码赋值并统计非 ASCII 字符熵/区块分布，终端侧严格管控外部投递 `.js` 脚本并拦截 `wscript.exe` 经 `ADODB.Stream` 落盘后派生子进程的调用链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26/](https://bazaar.abuse.ch/sample/9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26/)（来源池：`live_malwarebazaar` · 记录交付名 `approval.js`）
  * **完整 SHA-256**：`9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26`（加密归档 ZIP SHA-256：`1e615c2a0af6f3a6c927ea3e5ee53d7d522b71e6f5240eca119cdd3ba8a5d039`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT_9773d36ac595_9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT_9773d36ac595c8e0.js`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9773d36ac595c8e0\9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9773d36ac595c8e0\9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26.zip`
