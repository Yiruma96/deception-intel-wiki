# [sample] Web_202212_QakBot_SVGSmuggling_OffscreenCircle_ZIPBlob_f3c30d9b（QakBot 画布外假绿圆掩护与内联 JS 分块合成加密 ZIP/ISO 走私实样）

* **攻击类型**：Web 矢量图走私与载荷投递（SVG HTML Smuggling / Defense Evasion）· 在 `.svg` 不可见负坐标放置占位图形伪装普通矢量图，打开即自动执行内联 JS 分块解码并合成受密码保护的 ZIP 触发 ISO 镜像落地
* **活跃时间与地区**：2022-12-18 首次捕获 · 面向企业邮箱用户分发（原始档案未披露具体受害地区、感染人数与涉案金额）；样本文件体积 `535,489` 字节
* **涉事软件与样本**：
  * **诱饵文件名与结构**：`image.svg`（体积 `535,489` 字节；含画布外负坐标 `<circle>` 掩护元素及 CDATA 内联走私脚本，内嵌加密归档 `attachment.zip` / 内部条目 `Calculation5639.iso`）
  * **恶意家族**：`QakBot-SVG-Smuggling`（情报标签：`pw-abc333, Qakbot, Quakbot, svg`）
  * **网络与域名特征**：全离线自包含 SVG，无外部下载域名、无网页密码输入表单（仅声明 W3C SVG 1.1 标准头部）
  * **SHA-256**：`f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/QakBot-SVG-Smuggling_f3c30d9bbc84_f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/QakBot-SVG-Smuggling_f3c30d9bbc84456d.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装图像文件 `image.svg` 投递与画布外图形掩护

* **行为序列与强迫交互**：
  1. 攻击者通过恶意邮件线程投递看似常规矢量图片的 `image.svg`，利用图形格式规避邮箱边界网关对压缩包或可执行镜像附件的阻断。
  2. 为防止部分静态规则直接将无绘制图元的纯脚本 SVG 判为空白异常文件，攻击者在不可见负坐标位置（`cx="-100" cy="-100"`）放置一个绿色圆形占位节点作为合法矢量结构掩护。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本地实样字节内无可见文字或界面 UI 提示）。

#### 阶段 2：浏览器打开自动解码并合成 `attachment.zip` 触发下载

* **行为序列与强迫交互**：
  1. 受害者在浏览器打开 `image.svg` 后无需任何交互点击，`<script type="text/javascript"><![CDATA[...]]></script>` 立即在页面加载时自动运行。
  2. 脚本对静态内嵌的超长 Base64 字符串变量 `FSA9yNSC` 执行解码并按 `512` 字节分块写入 `Uint8Array` 缓冲区，在本地内存拼装为 `application/zip` 类型的 `File`/`Blob` 对象（命名 `attachment.zip`），随即生成临时对象 URL 并自动跳转触发本地下载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：加密压缩包解压与 `Calculation5639.iso` 磁盘镜像落地（行为边界）

* **行为序列与强迫交互**：
  1. 落地生成的 `attachment.zip` 为加密 ZIP 归档（对应情报标签口令 `abc333`），其目录条目包含 `Calculation5639.iso`（未压缩大小 `960,512` 字节），借助密码加密阻碍终端杀软直接扫描内部光盘镜像。
  2. 受害者依前置邮件线程指示输入口令解压并双击挂载 `Calculation5639.iso` 后，即可触发内部 QakBot 木马执行链；当前单包实样覆盖至 ISO 封装投递环节，镜像内部载荷未在静态阶段进一步展开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **画布外占位图元与内嵌 ZIP 目录条目实证**：
  * 样本头部仅包含单一负坐标 `<circle>` 标签，尾部 Base64 字符串的 ZIP 中央目录（EOCD）清晰可见内部封装的 ISO 文件名 `Calculation5639.iso`：
```xml
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN" "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<svg version="1.1" xmlns="http://www.w3.org/2000/svg">
  <circle cx="-100" cy="-100" r="10" fill="green" />
  <!-- <![CDATA[ 内联分块 Base64 解码构造 attachment.zip，内部加密条目为 Calculation5639.iso (960,512 B) ]]> -->
</svg>
```
* **走私架构原理与防御缓解**：
  * **架构原理（初始访问 / 防御规避）**：早期典型的将 HTML Smuggling 迁移至 `.svg` 载体的实现——通过画布外占位图元充当格式伪装，在浏览器端离线将分块解码数据重组为加密 ZIP 触发下载，绕过邮件网关与网络下载流量检查。
  * **防御缓解措施**：针对从本地或邮件附件打开的 `.svg` 文件，禁止执行内联 `<script>` 并阻断由图片上下文生成的 `blob:` 压缩包/光盘镜像（`.zip`/`.iso`）自动下载；对仅含画布外不可见图元却携带巨型脚本数据块的矢量图文件直接实施拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地归档实样静态核验与原样本档案整理）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar`（家族分类：`QakBot-SVG-Smuggling`；原始文件名 `image.svg`；标签：`pw-abc333, Qakbot, Quakbot, svg`）
  * **SHA-256**：`f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/QakBot-SVG-Smuggling_f3c30d9bbc84_f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/QakBot-SVG-Smuggling_f3c30d9bbc84456d.svg`
  * **关联本地历史归档路径**：[f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f3c30d9bbc84456d/f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.svg)
