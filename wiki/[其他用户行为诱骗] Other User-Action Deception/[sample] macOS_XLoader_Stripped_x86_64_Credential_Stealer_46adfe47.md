# [sample] macOS XLoader 124 KB 深度去符号 x86_64 Mach-O 凭据窃取与键盘记录实样（46adfe47）

* **攻击类型**：其他用户行为诱骗（macOS 深度去符号原生窃密载荷） · 防御规避 / 凭据窃取与外传（全量字符串加密并压减导入表至单系统库 `_dlsym` 动态解析；本地静态字节不含密码框或权限诱导界面）
* **活跃时间与地区**：2021-08-02 首次捕获归档（来源池：`local_malwarebazaar_mac`） · 原档案未披露本单包实样的具体受害地区分布、感染数量与涉案金额
* **涉事软件与样本**：
  * **恶意家族与关联活动**：`XLoader (FormBook macOS)`（关联事件：`[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链`）
  * **文件格式与体量**：`x86_64` 64 位小端 Mach-O 可执行文件（魔数 `0xfeedfacf`，实测 `127,824` 字节，`ncmds=14`）
  * **签名与证书**：完全未签名（无 `LC_CODE_SIGNATURE` 命令，证书链与 Entitlements 均为空）
  * **依赖库与符号表**：仅链接 `/usr/lib/libSystem.B.dylib` 与 `/usr/lib/dyld`（无 `AppKit` 等图形框架）；`LC_SYMTAB` 仅保留 `4` 项符号（含 `_dlsym` 与 `dyld_stub_binder`），明文 URL、路径与提示文本全量缺失
  * **SHA-256**：`46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d`（原始归档 ZIP SHA-256：`73510fb2dd55c8d39fceccaac4a6c695e2db4ec3d4e19f47da648527ca4ab970`，体积 `87,541` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/XLoader_(FormBook_macOS)_46adfe4740a1_46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/XLoader_(FormBook_macOS)_46adfe4740a12645.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台社工诱饵投递与无签名载荷落地

* **行为序列与强迫交互**：
  1. 2021-08-02 归档实样为 `127,824` 字节的纯 `x86_64` Mach-O 载荷；依据原档案与同家族情报，`FormBook` / `XLoader` 商业窃密套件通常伪装为财务对账单、发票或办公软件安装包投递至 macOS 终端（本单包未包含前置投递载体，静态不可见）。
  2. 二进制未携带任何 Apple 开发者签名证书或 Ad-Hoc 签名记录，需借助社工欺骗引导受害者忽略安全提示后启动运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：深度去符号启动与 `_dlsym` 运行时动态解析

* **行为序列与强迫交互**：
  1. 二进制采用极限静态对抗：导入依赖仅存 `/usr/lib/dyld` 与 `/usr/lib/libSystem.B.dylib`，`LC_SYMTAB` 仅保留 `4` 项符号，全文件零明文 URL、C2 域名或 UI 文案。
  2. 载荷依靠唯一导入执行符号 `_dlsym` 在运行期动态解析高敏系统框架接口并解密内存配置，静默进入执行态（静态未见 `AppKit` 或假密码框诱导 UI 特征）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：后台持久化驻留与键盘/凭据窃密（原档案家族情报口径）

* **行为序列与强迫交互**：
  1. 依据原档案记录的 `XLoader` 家族行为，载荷于内存中解密运行配置后创建用户级持久化项（如 `LaunchAgents`），并在无前台诱导弹窗的状态下后台窃取浏览器保存凭据、剪贴板数据与键盘击键记录。
  2. 静态边界说明：上述键盘记录、剪贴板读取与 `LaunchAgents` 持久化行为均源自原档案情报归属；受限于本样本极简导入表与字符串全加密，静态字节层无法直接提取对应敏感 API 或文件路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密信道外传窃密数据

* **行为序列与强迫交互**：
  1. 依据原档案情报，收集到的系统凭据与击键数据最终经由加密网络信道外传至远端 C2 服务器。
  2. 因配置与域名均在运行时解密生成，静态二进制中不包含可提取的明文外联端点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **深度去符号与最小化导入指纹（实样 `46adfe47...bin`，127,824 字节）**：
  * **头部与节结构**：64 位小端 `x86_64` Mach-O（`0xfeedfacf`，`ncmds=14`），不含 `LC_CODE_SIGNATURE` 命令。
  * **静态结构锚点（`4` 项符号，零明文行为字符串）**：

```text
[Mach-O x86_64 Stripped Binary (127,824 bytes)]
- Header   : magic=0xfeedfacf (x86_64), ncmds=14, LC_CODE_SIGNATURE=Absent
- Segments : __PAGEZERO, __TEXT, __DATA, __LINKEDIT
- Dylibs   : /usr/lib/dyld, /usr/lib/libSystem.B.dylib
- Symbols  : nsyms=4 (radr://5614542, __mh_execute_header, _dlsym, dyld_stub_binder)
- Strings  : 零明文 C2 URL、零凭据路径、零界面弹窗文案
```

* **架构原理与防御缓解措施**：
  * **架构原理**：通过全量剥离符号与加密静态字符串，将所有高敏系统 API 的寻址延迟至运行时 `_dlsym` 动态解析，从而使依赖静态字符串和导入表特征的传统检测全面失效。
  * **防御缓解措施**：在终端静态准入层对“未签名 + 仅依赖 `libSystem.B.dylib` + 极低符号计数且依赖 `_dlsym`”的可执行体提高异常评级；在运行时层结合行为监控拦截未签名进程动态加载监控框架、访问浏览器凭据库及建立用户级持久化项的组合链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案及本地落盘实样静态核验整理；关联家族事件参考：`[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链`）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档（SHA-256：`46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d`）**：[https://bazaar.abuse.ch/sample/46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d/](https://bazaar.abuse.ch/sample/46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d/)
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/XLoader_(FormBook_macOS)_46adfe4740a1_46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/XLoader_(FormBook_macOS)_46adfe4740a12645.bin`
  * **语料归档本地路径**：[46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/46adfe4740a12645/46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d) / [46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d.zip)
