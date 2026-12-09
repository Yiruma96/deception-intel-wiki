# [sample] Windows 2026-12 LxBaseRAT（Sales Agreement.vbs 拟态企业配置变量与高熵注释填充实样 · 649f6208）

* **攻击类型**：其他用户行为诱骗 · 商务销售协议附件伪装、拟态企业词表填充混淆与静默脚本派生（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，标签 `LxBaseRAT, vbs`） · 面向 Windows 商务办公终端；具体受害地区、感染数量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **诱饵文件名与载体**：原始交付文件名 `Sales Agreement CXVT_EP 28 DEC.2026.vbs`（明文 ASCII VBScript，体积 `327,065` 字节 / `1,549` 行，文件首行为 `Dim FastIndex5969`；无数字签名）
  * **归档家族与边界说明**：`LxBaseRAT-VBS`（MalwareBazaar 标签：`LxBaseRAT, vbs`；注：外层 `.vbs` 明文中不含 `LxBaseRAT` 标识、硬编码 C2 域名或任何密码框/权限弹窗 UI，原历史索引曾误挂至无关 APT 事件页）
  * **运行时派生指标**：通过自定义异或解码器还原 `Scripting.FileSystemObject`、`WScript.Shell`、`%TEMP%` 与 `%SystemRoot%\System32\wscript.exe //B //nologo`，落地 `%TEMP%\<8–12位随机小写>.vbs`
  * **SHA-256**：`649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0`（本地加密归档 ZIP SHA-256：`8a351ff831567aeed8896bb8ab013ad16c7890774877205562d57f7ef9f9ae23`，体积 `237,647` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/LxBaseRAT-VBS_649f6208250f_649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/LxBaseRAT-VBS_649f6208250f218d.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：年底 B2B 销售协议附件诱骗投递

* **行为序列与强迫交互**：
  1. 攻击者将投递脚本伪装为年底商贸销售协议文件 `Sales Agreement CXVT_EP 28 DEC.2026.vbs`，诱使企业商务或法务人员在 Windows 资源管理器中双击打开，由系统 `wscript.exe` 接管执行。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"Sales Agreement CXVT_EP 28 DEC.2026.vbs"`（英语：“销售协议 CXVT_EP 2026年12月28日.vbs”）

#### 阶段 2：拟态企业遥测变量与高熵注释对抗静态识别

* **行为序列与强迫交互**：
  1. 样本前半段摒弃常规随机乱码标识符，改用成片拟态企业配置变量（如 `FastIndex5969 = "emea-7661"`、`SecondaryCatalog7252`、`FinalConfig6479`、`LocalReport1030`、`FullSession2958`）与 `Mod 97` 无害数学校验函数填充逻辑。
  2. 文件后半段附加 800 余行高熵 ASCII 单引号注释（`'bo...` 与 `' record flushed <编号>`），用于掩盖静态文本熵值分布并干扰特征扫描。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：分段数据解码与无提示 `wscript.exe` 派生

* **行为序列与强迫交互**：
  1. 主体逻辑将 `CommonTracker7711`、`ActiveSegment3482`、`RawRule9471` 与 `LightContext2289` 四个分段字符数组拼接并解码为二阶段脚本。
  2. 脚本经自定义异或函数 `CachedParser297` 还原出 `Scripting.FileSystemObject` 与 `WScript.Shell`，将二阶段脚本写入 `%TEMP%\<8–12位随机>.vbs`。
  3. 随后以隐藏窗口参数静默拉起 `%SystemRoot%\System32\wscript.exe //B //nologo "<临时.vbs>" "<自身路径>"` 等待其执行完成，并在退出前删除临时脚本。
  4. 静态分析边界说明：外层脚本未见明文网络地址或密码采集 UI，其远控归因来自 MalwareBazaar 家族标注；内部编码段未作动态执行展开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **拟态企业变量、异或还原点与注释填充锚点（提取自本地实样 `649f6208...vbs`，非可执行摘要）**：

```text
Header Vars   : Dim FastIndex5969 : FastIndex5969 = "emea-7661" / SecondaryCatalog7252 / LocalReport1030
Chaff Logic   : Mod 97 校验填充函数 + 尾部 800+ 行高熵单引号注释 ('bo... / ' record flushed <id>)
XOR APIs      : CachedParser297() 运行期还原 Scripting.FileSystemObject, WScript.Shell, %TEMP%
Drop & Run    : 写入 %TEMP%\<8-12位随机>.vbs -> wscript.exe //B //nologo "<temp.vbs>" "<ScriptFullName>" -> DeleteFile
```

* **对抗架构与防御缓解**：
  * **架构原理（Execution / Defense Evasion）**：利用企业业务语义命名变量伪装为常规运维/配置脚本，以高熵注释混杂与分段异或 API 名称规避基于敏感词表的静态拦截。
  * **防御缓解措施**：邮件与终端边界阻断 `.vbs` 附件落地或取消其与 `wscript.exe` 的默认文件关联；检测脚本内含大量未引用拟态配置变量、大块高熵注释及 `wscript.exe //B //nologo` 派生临时 `.vbs` 的行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `LxBaseRAT-VBS_649f6208250f218d.vbs` 静态结构核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0/](https://bazaar.abuse.ch/sample/649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0/)
  * **完整 SHA-256**：`649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0`（`327,065` 字节；加密归档 ZIP SHA-256：`8a351ff831567aeed8896bb8ab013ad16c7890774877205562d57f7ef9f9ae23`，体积 `237,647` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/LxBaseRAT-VBS_649f6208250f_649f6208250f218d2fe09215c101a5aa1030b9a31fe1f0050aabf6e34fd4f0e0.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/LxBaseRAT-VBS_649f6208250f218d.vbs`
