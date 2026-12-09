# [sample] TA577 八进制编码 URI 钓鱼 PDF 与同形字 M365 登录诱骗实样（197e9e75）

* **攻击类型**：APT 邮件线程劫持与凭据钓鱼 · PDF 2.0 八进制转义 `/URI` 链接混淆规避与 Microsoft 365 同形字域名凭据窃取
* **活跃时间与地区**：2024-04-03（MalwareBazaar 捕获） · `TA577`（知名企业邮件线程劫持与勒索前哨组织，曾关联 Pikabot / QakBot / BlackBasta 投递）定向针对企业邮箱用户 · 原文未披露具体发案数与波及规模
* **涉事软件与样本**：
  * **原始样本形态**：`VOLUPTASW.pdf`（`%PDF-2.0` 格式，体积 `62,841` 字节） · 恶意家族：`TA577-OctalURI-M365-PDF`
  * **同形字钓鱼落地 URL**：`hxxps://loginmlcrosoftonline[.]wobilya[.]info/?OVRZ=SUO`（以小写字母 `l` 替换 `i` 构造 `mlcrosoft` 仿冒微软官方 `login.microsoftonline.com`）
  * **SHA-256**：`197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/TA577-OctalURI-M365-PDF_197e9e7523f0_197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/TA577-OctalURI-M365-PDF_197e9e7523f08c0f.pdf`（关联档案库：[197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/197e9e7523f08c0f/197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.pdf)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：劫持企业邮件回复链投递八进制转义 PDF 附件

* **行为序列与强迫交互**：
  1. 攻击者劫持既有企业邮件往来回复链，发送名为 `VOLUPTASW.pdf` 的 PDF 2.0 钓鱼文档。
  2. 文档在第 9 号对象 `/Annots` 注释动作中利用 PDF 规范支持的八进制字符转义语法编码恶意链接，使未完整实现 PDF 反序列化的邮件网关静态 URL 提取器无法直接匹配出 `https://` 明文外链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段邮件正文具体诱骗话术。

#### 阶段 2：诱导点击文档链接触发阅读器规范解码并跳转同形字钓鱼域

* **行为序列与强迫交互**：
  1. 受害者在支持 PDF 2.0 规范的阅读器中打开 `VOLUPTASW.pdf` 并点击文档内引导按钮或超链接区域。
  2. 阅读器自动将 `/URI` 字段中的八进制转义序列还原为完整 URL，随后拉起浏览器跳转至外观高度相似的同形字域名 `hxxps://loginmlcrosoftonline[.]wobilya[.]info/?OVRZ=SUO`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 PDF 内具体引导文案。

#### 阶段 3：高仿 Microsoft 365 登录页窃取企业凭据与会话

* **行为序列与强迫交互**：
  1. 远端网页借 `loginmlcrosoftonline` 视觉混淆冒充微软企业登录入口，诱导目标输入 Microsoft 365 账号密码或完成登录授权。
  2. 攻击者借此收割企业 M365 凭据与认证会话，或进一步用于投递后续恶意载荷。
* **真实诱骗原话 / 界面文案**：原文未披露远端登录网页具体文本内容（本地 PDF 文件自身不含 UI 密码输入框）。

---

### 真实样本静态逆向与代码对抗特征

* **PDF 2.0 八进制转义 `/URI` 静态提取（实样 `197e9e75...pdf`，62,841 字节）**：
  * **编码规避语法**：PDF 尾部第 9 号对象 `/Annots` 中的 `/URI` 动作将 `:`、`/`、`.`、`?`、`=` 分别替换为 `\072`、`\057`、`\056`、`\077`、`\075`：
```text
原始字节流：
/URI (https\072\057\057loginmlcrosoftonline\056wobilya\056info\057\077OVRZ\075SUO)

规范解码后（已脱敏）：
hxxps://loginmlcrosoftonline[.]wobilya[.]info/?OVRZ=SUO
```
  * **视觉同形字伪装与边界**：解码域名以小写 `l` 替换 `i` 伪造 `microsoftonline` 品牌前缀；PDF 文件自身仅承担点击跳转导流，远端落地页具体表单结构需结合动态访问上下文进一步核验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇依据原样本归档记录及本地实样静态核验整理，关联母页 `wiki/[APT攻击] APT Campaigns/[APT] TA551劫持企业邮件回复链投递带密码发票压缩包诱导输密解压与启用宏加载器案.md`）
* **真实下载样本**：
  * 来源：MalwareBazaar（首次捕获：`2024-04-03`） · SHA-256：`197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/TA577-OctalURI-M365-PDF_197e9e7523f0_197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/TA577-OctalURI-M365-PDF_197e9e7523f08c0f.pdf`
  * 本地档案库路径：[197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/197e9e7523f08c0f/197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.pdf)（原始加密归档：[197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/197e9e7523f08c0f/197e9e7523f08c0f990ef6ada4017d8bb69e3b286cb6ff43141cbfb8e5ca9b1a.zip)）
