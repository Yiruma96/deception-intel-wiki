# [sample] ClickFix 2026-12 商业虚拟机混淆脚本 smpackage.js 跨运行时虚拟化载荷实样（ba44ca2e）

* **攻击类型**：ClickFix 命令诱导 · 商业虚拟机混淆二阶段脚本加载器
* **活跃时间与地区**：首次捕获日期 `2026-12-05`（来源：MalwareBazaar 在野样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：混淆 JavaScript / JScript 载荷文件（原档记录交付名 `smpackage.js`，文件大小 `165,407` 字节）；关联恶意家族 `ClickFix-JScript`；混淆命名空间与虚拟机入口标识 `vmU`、`vmG_516a69`、`vmy_9894c3`；SHA-256 `ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067`（对应加密归档包 SHA-256 `91c62fa8b910343b54cec4dbcf8de73adae38bc29fdca3fe58d0d76a5dc7127b`；本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-JScript_ba44ca2e7aaa_ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-JScript_ba44ca2e7aaacbda.js`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置 ClickFix 网页诱骗触发二阶段脚本投递

* **行为序列与强迫交互**：
  1. 按档案所属行动上下文，攻击链前端通过假验证页面或假更新诱饵引导受害者运行命令或拉取二阶段脚本文件（`smpackage.js`）。
  2. 注：本单包实样仅为二阶段混淆 `.js` 文件实体，内部未包含前端 HTML 诱骗 UI 或剪贴板写入代码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：跨运行时环境探针初始化与全局对象代理钩子挂载

* **行为序列与强迫交互**：
  1. 脚本入口通过 `globalThis`、`self`、`window`、`global` 顺序探针统一解析当前宿主全局对象（`vmU`），并初始化全局状态命名空间 `vmG_516a69`。
  2. 在脚本末尾执行核心逻辑前，通过 `Object.defineProperty` 为 `window`、`console`、`navigator`、`document`、`MutationObserver`、`setTimeout`、`String`、`parseInt`、`atob`、`XMLHttpRequest`、`Error`、`JSON`、`Math` 等内置全局对象与浏览器接口逐一注册属性访问器钩子，实现运行时引用代理与防篡改隔离。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：字节码虚拟机解码与间接反射调度执行

* **行为序列与强迫交互**：
  1. 虚拟机调度器 `vmy_9894c3` 启动后，利用自定义字符表的解码器与伪随机数流生成器还原常量字符串池及操作码指令数组。
  2. 通过 `Reflect.apply`、`WeakMap`/`WeakSet`、`Proxy` 及 `Object.getOwnPropertyDescriptor` 等间接反射原语执行字节码，完全掩盖真实的 DOM 操作或网络通信调用链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：外部载荷交互与后续投递

* **行为序列与强迫交互**：
  1. 鉴于脚本尾部显式映射了 `XMLHttpRequest`、`MutationObserver`、`atob` 与 `document` 接口，其在浏览器或兼容 DOM 运行时执行后具备动态操作网页 DOM 及发起异步网络请求的潜力；具体最终外连 URL 与投递载荷被完全封装在加密字节码数组中，需结合动态执行环境方能还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **虚拟机商业混淆外壳**：
  * 全文约 165.4 KB 源码几乎全部由自定义二进制指令流解码器、操作码派发循环（`vmy_9894c3`）及两段编码字节码数组构成，字符串均经过自定义 Base64 映射表及异或流变换加密，常规静态正则扫描无法抽取明文域名、IP 或命令载荷。
* **多层次反射与反调试自保护**：
  * 脚本对原生调用链（如 `Function.prototype.call/apply`、`Reflect.apply`）进行引用缓存，并借助 `Proxy` 与 `WeakMap` 管理作用域与参数对象，同时在初始化前后将核心内置对象及 `XMLHttpRequest`、`MutationObserver`、`JSON`、`Math` 绑定至私有虚拟机命名空间属性描述符中，增加静态分析与动态插桩难度。
* **静态证据边界核验**：
  * 明文字节未出现 WSH `ActiveXObject` 调用串或硬编码外连 URL，网络接口仅在尾部的 `vmG_516a69` 属性代理注册块中以 `XMLHttpRequest` 标识符形式出现；该文件的 ClickFix 归属主要基于样本池与关联事件上下文。
* **防御判定要点**：针对“超大规模字节码虚拟机派发器 + 集中注册大量系统/网络内置对象属性描述符钩子”的结构性特征，静态层面可识别其商业虚拟机混淆壳体，行为层面需重点监控脚本引擎或浏览器上下文的动态外连与派生执行链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067`）：[bazaar.abuse.ch/sample/ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067/](https://bazaar.abuse.ch/sample/ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067/)
  * 样本总库归档（原始加密归档）：[ClickFix-JScript_ba44ca2e7aaa_ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-JScript_ba44ca2e7aaa_ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.zip)
  * 样本总库归档（解包载荷）：[ClickFix-JScript_ba44ca2e7aaacbda.js](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-JScript_ba44ca2e7aaacbda.js)
  * 调研语料本地路径：[ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ba44ca2e7aaacbda/ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.js)
