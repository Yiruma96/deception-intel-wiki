# [APT] 朝鲜关联组织利用无签名隐蔽Mach-O二进制(.macshare)部署SpectralBlur后门案

* **攻击类型**：APT 隐蔽二进制投递与 macOS 后门植入（朝鲜关联组织 `TA444` / `Sapphire Sleet` / `Bluenoroff` / `Stardust Chollima`，早期亦被追踪为 `Interception` 聚类；通过子域名下发无签名隐藏文件 `.macshare` / `mac.jpg` 部署 `SpectralBlur` Mach-O 后门）
* **活跃时间与地区**：2023 年 8 月（2023-08-16 样本首次从哥伦比亚 `CO` 提交至 VirusTotal，当时 0 款杀毒引擎检出，Censys 扫描与 VT 监测均始于 2023 年 8 月；2024 年 1 月 3 日 Greg Lesnewich 与 2024 年 1 月 4 日 Objective-See 公开完整技术分析）；波及 macOS 终端用户（含哥伦比亚等地区提交样本及 Objective-See 工具在野捕获记录），并与针对加密货币/区块链从业者的 `KANDYKORN`（`SockRacket`）钓鱼行动存在技术与基础设施关联。
* **涉事软件与样本**：
  * **恶意家族**：`SpectralBlur`（macOS x86_64 Mach-O 后门，与 `TA444` 另一后门家族 `KANDYKORN` / `SockRacket` 在符号与加密设计上存在显著相似性）
  * **下载域名与子域**：`pxaltonet[.]org`（通过 `auth` 子域下载 `.macshare`）
  * **伪装文件名与落盘路径**：`.macshare`（前缀 `.` 用于在 macOS Finder 中隐藏文件，除非用户开启显示隐藏文件）、`mac.jpg`（伪装为图片扩展名）；在野观测落盘路径 `/Users/Shared/.macshare`，同目录读取配置文件 `<恶意程序路径>.d`（如 `/Users/user/Downloads/macshare.d`）
  * **二进制属性与签名状态**：未签名（`code object is not signed at all`）64 位 Intel（`x86_64`）Mach-O 可执行文件（`EXECUTE`、`PIE`），基于 macOS SDK `13.3.0`（`MinOS: 13.0.0`）编译，仅动态链接 `/usr/lib/libSystem.B.dylib`，UUID `833902ac1aba3cee87dc52ac9f045f26`
  * **样本哈希**：
    * `SpectralBlur`（`.macshare`）：SHA-256 `6f3e849ee0fe7a6453bd0408f0537fa894b17fc55bc9d1729ae035596f5c9220`；SHA-1 `06c8c84fb0a85bdf3520608b0a5c910b77e3b8c1`
    * 关联同源家族 `SockRacket` / `KANDYKORN`（YARA 追溯捕获，SHA-256）：`0753859738620c7394f04220e273974982203a6ea1c2a30247149a9c8ff07037`、`1d6cf7159c8dd98299798b0985f62dd15cb2e64550cd57a9e747dc3bee5f46d8`、`c99729c39d197dd774e6febab5ec33abdf31f4404b4ffadad553efb3aa86192d`、`d2d60f678d0b881b3e079b46bdb813f9f7d8802a227aea46926e4bbd1838f9e5`、`d57a2e0c42c63659d6c09fc593fd5d272aec75b3629d9993b760142c731a191d`、`f91801b458d875cfe61f927d16202b3a853d07e89a66ca4663989878e94242ad`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：可疑域名托管与外部诱饵投递下载

* **行为序列与强迫交互**：
  1. `TA444` 攻击者搭建与既有聚类关联的恶意基础设施域名 `pxaltonet[.]org`，并在其 `auth` 子域名下托管恶意载荷 `.macshare`。
  2. 研究者通过 Censys 互联网扫描数据及 VirusTotal NetIoc 监控发现 `.macshare` 从 `auth.pxaltonet[.]org` 被下载投递；随后在进一步 YARA 追溯中，同源的 `KANDYKORN`（`SockRacket`）在一次钓鱼活动中被实际拉取落地，印证该集群通过社会工程钓鱼链路向目标 macOS 主机下发后门载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（技术分析报告聚焦于载荷发现、符号与二进制逆向，未公开原始钓鱼文本或社工对话内容）。

#### 阶段 2：共享目录隐藏落盘与无签名二进制触发执行

* **行为序列与强迫交互**：
  1. 在野遥测记录显示，该载荷使用 `.macshare` 或伪装图片后缀的 `mac.jpg` 命名，并在至少一台受感染 macOS 设备上落盘于共享目录 `/Users/Shared/.macshare`。
  2. 攻击者利用 macOS Finder 的隐藏文件规则，以英文句点 `.` 作为文件名前缀（`.macshare`），使文件在默认开启的 Finder 视图中不可见，降低普通用户的视觉察觉概率。
  3. 样本完全未进行 Apple 开发者代码签名（`WhatsYourSign` 与 `codesign -dvv` 均显示 `code object is not signed at all`），且在 2023 年 8 月首次上传 VirusTotal 时没有任何杀毒引擎检出，规避了基于签名与传统特征库的静态拦截，随后被触发运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（仅记录 `.macshare` 与 `mac.jpg` 的命名伪装及 `/Users/Shared/` 落盘行为）。

#### 阶段 3：读取加密配置、多进程派生与伪终端分配

* **行为序列与强迫交互**：
  1. 二进制启动后首先进入 `init` 函数，在当前运行路径后拼接 `.d` 生成配置文件路径（调用 `_sprintf_chk(..., "%s.d", malwaresPath)`），随后通过 `load_config` 调用 `fopen` 打开同目录下的配置文件（例如 `/Users/user/Downloads/macshare.d`）。
  2. 通过 `xcrypt` 自定义流加密函数对配置文件和网络流量进行解密/加密，其中用于密钥生成的随机 64 位值存储在配置起始地址 `0x100008c3a`。
  3. 配置加载完成后，`SpectralBlur` 执行 `fork` 派生子进程并调用 `posix_openpt` 与 `grantpt` 分配并初始化独立的伪终端（pseudo-terminal，句柄保存于 `pt`），后续连续执行 `fork` 与 `execve` 等操作，使自身以脱离/隔离的进程形态运行，增加动态分析与行为检测复杂度，同时为后续远程交互式 Shell 执行做好准备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密套接字回连 C2 与全功能后门指令执行

* **行为序列与强迫交互**：
  1. 程序派生新线程 `_mainthread`，调用 `openchannel` 与 `socket_connect` 连接配置中指定的远程 C2 服务器（通信封装在类 RC4 的自定义流加密中），随后进入 `mainprocess` 事件循环。
  2. `mainprocess` 持续调用 `read_packet` 接收并解密 C2 数据包，提取指令编号后遍历 `_procs` 结构体数组（命令号 `0x1` 至 `0xf`）分派并直接调用对应的 `_proc_*` 处理函数，并在执行后通过 `_write_packet_value` 回传状态结果：
     * **交互式 Shell 执行（`_proc_shell`）**：将 C2 下发的指令字符串直接 `write` 写入阶段 3 分配的伪终端描述符 `*pt` 中借助 `/bin/sh` 执行。
     * **文件与目录窃取/操纵（`_proc_dir`、`_proc_upload`、`_proc_upload_content`、`_proc_download`、`_proc_download_content`）**：支持列举目录、向 C2 上传本地文件及从 C2 下载并写入远端载荷。
     * **安全擦除销毁（`_proc_rmfile`）**：删除文件前先以 `"rb+"` 打开文件，计算长度（上限 `0x5000` 字节）并用全零缓冲区覆盖写入（`fwrite`）擦除数据，再调用 `unlink` 彻底删除。
     * **配置更新与生命周期控制（`_proc_getcfg`、`_proc_setcfg`、`_proc_testconn`、`_proc_hibernate`、`_proc_sleep`、`_proc_stop`、`_proc_die`、`_proc_restart`）**：支持在线读写配置、连通性测试、休眠及通过 `kill(*childPID, 0x9)` 强制终止子进程重启。

![阶段 4 实景（报告原图）：_read_packet 接收 C2 套接字数据包并调用 _xcrypt 进行类 RC4 流解密的反编译视图](../../assets/report_screenshots/p1_perm/g-les-github-io-5a96fe8c39_aea67e36.png)

![阶段 4 实景（报告原图）：SpectralBlur 保留符号表的 _mainprocess 及全部 _proc_* 后门指令函数列表](../../assets/report_screenshots/p1_perm/g-les-github-io-5a96fe8c39_929bb058.png)

![阶段 4 实景（报告原图）：同源家族 SockRacket（KandyKorn）能力画像及与 SpectralBlur 高度相似的指令模块对比](../../assets/report_screenshots/p1_perm/g-les-github-io-5a96fe8c39_db87daa4.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未剥离符号与核心导入 API**：编译时保留了完整函数符号表（通过 `nm -s __TEXT __text` 可见 `_init`、`_load_config`、`_save_config`、`_openchannel`、`_read_packet`、`_write_packet`、`_xcrypt`、`_mainprocess`、`_mainthread` 及全套 `_proc_*`），导入 `_connect`、`_socket`、`_recv`、`_send`、`_fork`、`_execve`、`_dup2`、`_posix_openpt`、`_grantpt`、`_kill`、`_unlink`、`_getpwuid`、`_gethostbyname` 等 POSIX 接口。
* **配置文件拼接与加载片段**：
  ```c
  init(...) {
      _sprintf_chk(config, 0x0, 0x41a, "%s.d", malwaresPath);
      ...
      loadConfig(...);
  }
  ```
* **类 RC4 自定义流加密（`_xcrypt`）与密钥初始化**：
  ```c
  *qword_100008c3a = sign_extend_64(rand()) + time(0x0) + sign_extend_64(rand() * rand());
  ```
* **命令分派结构体数组（`_procs`）与调度循环**：
  ```c
  // _procs 数组（0x100008000 起，每项 0xc 字节）映射关系：
  // 0x1: _proc_none           0x6: _proc_download    0xb: _proc_hibernate
  // 0x2: _proc_shell          0x7: _proc_rmfile      0xc: _proc_sleep
  // 0x3: _proc_dir            0x8: _proc_testconn    0xd: _proc_die
  // 0x4: _proc_upload         0x9: _proc_getcfg      0xe: _proc_stop
  // 0x5: _proc_upload_content 0xa: _proc_setcfg      0xf: _proc_restart
  ```
* **伪终端执行（`_proc_shell`）与安全覆写删档（`_proc_rmfile`）**：
  ```c
  // _proc_shell：向预先通过 posix_openpt 打开的伪终端写入 C2 命令
  if (write(*pt, var_10 + 0x10, strlen(var_10 + 0x10)) <= 0x0) {
      var_4 = _write_packet_value(var_8, *var_10, 0x0);
  }

  // _proc_rmfile：先以 0x00 覆写最多 0x5000 字节再 unlink
  file = fopen(var_18, "rb+");
  if (file != 0x0) {
      fseek(file, 0x0, 0x2);
      var_28 = ftell(file);
      fseek(file, 0x0, 0x0);
      var_30 = 0x5000;
      if (var_28 < var_30) { var_30 = var_28; }
      var_38 = malloc(var_30);
      _memset_chk(var_38, 0x0, var_30, 0xffffffffffffffff);
      fwrite(var_38, 0x1, var_30, file);
      free(var_38);
      fclose(file);
  }
  rdx = unlink(var_18);
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [100DaysofYARA - SpectralBlur](https://g-les.github.io/yara/2024/01/03/100DaysofYARA_SpectralBlur.html)
  * [Analyzing DPRK's SpectralBlur - Objective-See](https://objective-see.org/blog/blog_0x78.html)
* 本地真实样本总库归档（SHA-256 `6f3e849ee0fe7a6453bd0408f0537fa894b17fc55bc9d1729ae035596f5c9220`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Lazarus_6f3e849ee0fe7a6453bd0408f0537fa894b17fc55bc9d1729ae035596f5c9220.zip`
