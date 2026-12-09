# [sample] 南亚 Confucius APT 2021-02 双 OLE Package 嵌套武器化 RTF（update.bin 实样）

* **攻击类型**：APT 定向鱼叉攻击 · 伪装官方更新文件的武器化 RTF 文档（双 OLE Package 嵌入与漏洞/诱点载荷投递）
* **活跃时间与地区**：2021-02-07（首次捕获/归档） · 南亚地区（归属南亚国家背景组织 Confucius，与 Patchwork 基础设施频繁重叠，主要针对巴基斯坦与南亚政军目标） · 原文未披露具体发案数、感染量或受害机构名单
* **涉事软件与样本**：伪装更新文件名 `update.bin`（实为标准 RTF 文档，体积 `234,473` 字节 / `234 KB`） · 恶意组织/家族标签 `Confucius`（`Confucius-DualPackage-RTF` / `AveMariaRAT`） · 内嵌载荷结构双原生 OLE 打包对象（`\objemb` + `\objclass Package` + `\objdata`） · 关联事件 `[[[APT] Confucius APT 仿冒军警安全警报Word宏与后门切换行动]]` · SHA-256：`8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Confucius-DualPackage-RTF_8ecf1c276e10_8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Confucius-DualPackage-RTF_8ecf1c276e10e3f3.rtf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装官方更新文件投递与格式掩饰

* **行为序列与强迫交互**：
  1. 南亚背景威胁组织 `Confucius` 面向巴基斯坦与南亚政军目标，以伪装公文或远程模板阶段加载的形式投递命名为 `update.bin` 的诱饵文件（与同组织密码加密宏文档 `Pegasus_List.docm` 形成明文 RTF 与加密宏文档的对比形态）。
  2. 该样本外部以 `.bin` 命名伪装为更新二进制文件，但其实际文件头部魔数与内容结构为标准 RTF 文档（`234,473` 字节），诱导目标通过 Microsoft Word 或关联组件打开加载。
* **真实诱骗原话 / 界面文案**：

> **【伪装诱饵文件名】**
> * `"update.bin"`（伪装为更新文件；原文未披露配套邮件或文档正文诱饵话术）

#### 阶段 2：RTF 文档解析连续嵌入的双 OLE Package 对象

* **行为序列与强迫交互**：
  1. 当受害者终端的 Word 加载解析 `update.bin` 时，文件头部呈现标准 Word 字体表与主题表结构。
  2. 在 `{\rtf1 ...}` 主体结构内，文档连续嵌入 2 个原生 OLE 打包对象（`\objemb` + `\objclass Package` + `\objdata`），将二进制载荷隐藏于文档前置正文结构之后的嵌入数据块中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发漏洞或诱点执行二阶段远控窃密载荷

* **行为序列与强迫交互**：
  1. Word 解析双 `Package` OLE 对象后，结合经典公式编辑器/OLE 漏洞或诱导交互触发二阶段载荷拉取与释放。
  2. 最终在目标主机落地 `Confucius` 远控与窃密后门（样本归档家族标签含 `AveMariaRAT`）。（注：本单包实样中无交互式 UI 密码输入框，可读文本区亦未见明文网络回连 URL，双 OLE 对象内部载荷解压及动态回连行为需结合完整字节流解析或沙箱运行进一步确认。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **RTF 容器与双 OLE Package 字节特征（实样 `8ecf1c27...rtf`，`234,473` 字节）**：
  * **文件头与结构布局**：文件魔数为标准 RTF 头 `{\rtf1`（十六进制 `7b5c72746631...`），前部包含 Word 标准字体表与主题表；尾部可见大段 `0x00`/`0xff` 填充区域并紧接二进制嵌入数据块。
  * **双 OLE 对象嵌入指标**：RTF 对象结构解析命中 `objdata=2`、`objemb=2`、`objclass=['Package', 'Package']`。
  * **静默隐藏与格式伪装手法**：可读字符区域未暴露明文 URL 或脚本片段，采用“正常文档格式头前置 + 双重原生 OLE Package 二进制块后置 + 非典型 `.bin` 扩展名伪装”的结构规避常规文本关键字扫描与简单扩展名过滤。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于原样本归档记录及本地实样静态取证整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] Confucius APT 仿冒军警安全警报Word宏与后门切换行动.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · 完整 SHA-256：`8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Confucius-DualPackage-RTF_8ecf1c276e10_8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Confucius-DualPackage-RTF_8ecf1c276e10e3f3.rtf`
  * 语料库离线归档路径：[8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.rtf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8ecf1c276e10e3f3/8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.rtf)、[8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.zip)
