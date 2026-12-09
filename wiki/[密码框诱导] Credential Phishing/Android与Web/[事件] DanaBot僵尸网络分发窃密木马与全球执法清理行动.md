# [事件] DanaBot僵尸网络分发窃密木马与全球执法清理行动

* **攻击类型**：高危权限诱导 / 模块化恶意软件即服务（MaaS） · 银行木马、浏览器网页注入（Web Injects）、信息窃密与勒索软件初始访问投放（Initial Access）
* **活跃时间与地区**：2018 年 5 月首次发布（2021 年 10–11 月大规模供应链投递，2022 年 3 月针对乌克兰国防部及国安会服务器发起 DDoS，2025 年 3 月编译最新 4006 构建版本），2025 年 5 月 19–22 日由欧洲刑警组织（Europol）与欧洲司法组织（Eurojust）联合多国开展 **Operation Endgame 2.0** 执法清理行动 · 全球范围（涉案受害端分布广泛，并在中东和东欧存在针对政府官员的定向间谍活动；执法参与国覆盖加拿大、丹麦、法国、德国、荷兰、英国与美国） · 2025 年 5 月行动周共摧毁约 **300** 台服务器、阻断 **650** 个域名、对 **20** 名核心嫌疑人签发国际逮捕令（其中 **18** 人于 5 月 23 日列入欧盟通缉要犯名单），扣押价值 **350 万欧元**加密货币（使 Operation Endgame 累计查扣总额超过 **2,120 万欧元**）；Zscaler ThreatLabz 累计追踪到至少 **85** 个独立构建版本号（4 个主要大版本）及超过 **50** 个关联代理商（affiliates）代号
* **涉事软件与样本**：恶意家族 **DanaBot**（又名 *DanaTools*，Delphi 编写的模块化 MaaS 平台，含加载器、主模块及 Tor 等外部模块，最新追踪版本号 `4006`）；同期被 Operation Endgame 2.0 协同打击的恶意家族还包括 `Bumblebee`、`Lactrodectus`、`Qakbot`、`Hijackloader`、`Trickbot`、`Warmcookie`；部分攻击者通过第三方加载器 `HijackLoader` 和 `SmokeLoader` 直接部署 DanaBot 主模块，DanaBot 自身亦作为二阶段投递器下发 `DarkGate`（v7）、`Lumma`（v4）窃密木马以及 `Cactus`、`GlobeImposter` 勒索软件；**核心 IOCs**：告警/回连 C2 IP `149.28.241[.]120`、`91.243.50[.]68`，主模块 C2 IP `77.239.101[.]139`、`77.239.99[.]248`、`77.91.76[.]17`、`149.28.127[.]237`，Tor 备用 C2 域名 `y3wg3owz34ybihfulzr4blznkb6g6zf2eeuffhqrdvwdp43xszjknwad[.]onion`；样本 SHA-256：`2f8e0fc38eaf08a69653f40867dcd4cc951a10cd92b8168898b9aa45ba18a5c8`（DanaBot 主模块）、`871862d1117fd7d2df907406a3ce08555196800b0ef9901dd4c46f82b728263d`（DanaBot 主模块）、`e2c228d0bf460f25b39dd60f871f59ea5ef671b8a2f4879d09abae7a9d4d49fb`（DanaBot 投递的 DarkGate v7）、`75ff0334d46f9b7737e95ac1edcc79d956417b056154c23fad8480ec0829b079`（DanaBot 投递的 Lumma v4）；Zscaler 检出命名 `Win32.Downloader.Danabot`、`Win32.Banker.Danabot`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：MaaS 平台租赁与多渠道初始分发

* **行为序列与强迫交互**：
  1. DanaBot 运营方在地下论坛按月出租 MaaS 服务（月费从数百至数千美元不等），向每位购买权限的代理商（affiliates，ThreatLabz 已识别出超过 50 个代理商代号，如 `1stick`、`afas0291`、`baskerd`、`himars`、`interac`、`oracle`、`soulreaver2020` 等）提供同样使用 Delphi 编写的客户端管理程序，用于定制生成载荷、更新配置与管理受害主机。
  2. 攻击者结合钓鱼邮件、仿冒发票/账单、破解软件下载及供应链攻击（如 2021 年 10–11 月大规模供应链投递活动）分发 DanaBot 加载器；部分攻击行动亦借助 `HijackLoader` 或 `SmokeLoader` 直接投放 DanaBot 主模块。
* **真实诱骗原话 / 界面文案**：原文（Europol 与 Zscaler 公开报告）未披露具体钓鱼邮件或诱骗落地页的逐字文本（原旧档案概述分发诱饵以伪造账单与盗版破解软件下载为主）。

#### 阶段 2：端侧提权、持久化驻留与防护规避

* **行为序列与强迫交互**：
  1. 受害者运行载荷后，DanaBot 加载器负责拉取并执行核心主模块，并根据当前运行权限采取差异化持久化策略：若具备管理员权限，则创建恶意 Windows 服务，将 `ImagePath` 指向合法的 `svchost.exe` 并将 `ServiceDLL` 指向 DanaBot 自身文件路径；若不具备管理员权限，则通过写入 Windows 注册表 `Run` 自启动键值实现开机运行；同时可创建伪随机命名的 Windows 计划任务保持驻留。
  2. 恶意程序支持通过控制指令（如指令 ID `9`、`15`、`17`、`18`）重新以管理员权限执行自身、向系统添加防火墙放行规则（firewall exclusions），并借助保护模块（protector module）将 DanaBot 注入目标进程（如 Windows 任务管理器）以隐藏主模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段向终端用户展示的交互文案。

#### 阶段 3：加密回连与浏览器网页注入 / 凭据窃取

* **行为序列与强迫交互**：
  1. 主模块通过硬编码 C2 IP（或按需拉取的 Tor 备用客户端及 `.onion` 地址）经由代理节点与后端服务器通信，采用 1024 位 RSA 与 256 位 AES-CBC 加密的自定义 TCP 二进制协议建立连接并上报主机环境信息（系统版本、管理员权限状态、进程完整性级别、架构、时区偏差等）。
  2. 运营方通过管理端向指定 IP 或 `bot_id` 下发命令，开启网页操纵（Web Injects，向浏览器注入或修改任意 HTML/JavaScript 内容、重定向或屏蔽特定网站）、表单抓取（Form Grabber）、键盘记录（Keylogger）、剪贴板劫持（Clipboard Hijacking），并从浏览器、FTP、SSH 与邮件客户端中全量提取凭据。
* **真实诱骗原话 / 界面文案**：原文未披露网页注入生成的具体仿冒表单页面逐字文案。

#### 阶段 4：全功能远控监视、文件搜刮与二阶段勒索/间谍收割

* **行为序列与强迫交互**：
  1. 在金融欺诈与窃密场景外，DanaBot 亦被疑似国家级威胁行为体用于针对中东及东欧政府官员的定向网络间谍活动，利用其内建的文件抓取器（File Grabber，支持浏览、下载与删除目标文件及加密货币钱包）、屏幕截图、桌面视频录制、SOCKS 代理、VNC 远程桌面接管与 Shell 命令执行能力实施深度控制。
  2. 在商业犯罪生态中，DanaBot 作为“初始访问（Initial Access）”枢纽，通过下发 `DarkGate`（v7）、`Lumma`（v4）等其他窃密木马或直接向受害主机投放 `Cactus`、`GlobeImposter` 等勒索软件，形成完整的犯罪变现链条；此外在 2022 年 3 月俄乌冲突初期，曾有 DanaBot 实例被用于向感染终端推送 DDoS 模块，攻击乌克兰国防部 Webmail 服务器及乌克兰国家安全与国防委员会关联服务器。
  3. 2025 年 5 月 19 日至 22 日，Europol 与 Eurojust 在海牙设立联合指挥所，协调 7 国执法力量展开 **Operation Endgame 2.0**，在源头端查封约 300 台服务器与 650 个域名并通缉 20 名关键操盘手。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **基于硬件 GUID 的伪随机载荷/注册表命名算法（Build 4006）**：
  * 早期 DanaBot 利用主机名生成文件名、注册表项与计划任务名；在 2025 年 3 月编译的最新 `4006` 版本中，木马读取注册表 `HKLM\System\CurrentControlSet\Control\IDConfigDB\Hardware Profiles\<subkey>\HwProfileGuid` 计算 MD5（大写），在末尾拼接对应工件（artifact）的唯一数字字符后再次计算 MD5，并结合两套硬编码字符集（`custom_charset1 = "wrtpsdfhlzcvbnm"`，`custom_charset2 = "qeyuioaqeyuioaqe"`）映射生成字母串。Zscaler ThreatLabz 据此还原了用于本机感染排查（`danadetector`）的复现脚本：

```python
import hashlib
import winreg

def danabot_random(input_hash: str, custom_charset1: str, custom_charset2: str) -> str:
   out = bytearray()
   rand_str_len = 0
   for c in input_hash:
       char_int = int(c, 16)
       if char_int >= 6:
           rand_str_len = char_int
           break
   char1 = int(input_hash[0], 16)
   if char1 <= 7:
       charset_char = custom_charset1[char1].upper()
       out += charset_char.encode()
   else:
       charset_char = custom_charset2[char1].upper()
       out += charset_char.encode()
   if rand_str_len < 2:
       return out.decode()
   remaining_len = rand_str_len - 2 + 1
   for c in input_hash[1:]:
       if not remaining_len:
           break
       hash_char = int(c, 16)
       if hash_char <= 7:
           charset_char = custom_charset1[hash_char]
           out += charset_char.encode()
       else:
           charset_char = custom_charset2[hash_char]
           out += charset_char.encode()
       remaining_len -= 1
   return out.decode()

def calculate_danabot_host_hwid() -> str | None:
   reg_instance = winreg.ConnectRegistry(None, winreg.HKEY_LOCAL_MACHINE)
   key_instance = winreg.OpenKey(reg_instance, r"System\CurrentControlSet\Control\IDConfigDB\Hardware Profiles")
   hw_guid = None
   for i in range(10):
       try:
           sub_key_instance = winreg.OpenKey(key_instance, winreg.EnumKey(key_instance, i))
           hw_guid = winreg.QueryValueEx(sub_key_instance, "HwProfileGuid")[0]
           break
       except:
           continue
   if not hw_guid:
       print("Failed to find hardware GUID")
       return
   danabot_host_hwid = hashlib.md5(hw_guid.encode()).hexdigest().upper()
   return danabot_host_hwid
```

* **自定义 TCP 二进制通信包头与请求体结构**：
  * DanaBot 不使用常见的 Web 服务器与脚本语言搭建管理后台，而是采用 Bot → Proxy → Backend Server 的四段式架构与自定义二进制协议（1024-bit RSA + 256-bit AES-CBC 加密），不同版本使用如下消息头与载荷结构：

```c
struct encoded_header_type_1 {
 uint64_t sizeof_packet_data;
 uint32_t compression_type;
 uint64_t random_value;
 uint64_t sumof_random_value; // random_value + sizeof_packet_data
};
struct sub_header_type_2 {
 uint8_t data[];
 uint8_t random_data[];
 uint32_t sizeof_packet_data;
 uint32_t compression_type;
};
struct encoded_header_type_2 {
 uint32_t total_packet_size;
 sub_header_type_2 s_header_type_2;
};
struct encoded_header_type_3 {
 uint32_t sizeof_packet_data;
 uint32_t sizeof_packet_data_with_random_values;
 uint8_t compression_type;
};

struct data_t {
 uint8_t size;
 BYTE data[32];
};
struct sig_t {
 uint32_t size;
 uint32_t crc32;
 BYTE data[32];
};
struct system_info_t {
 uint32_t version;
 uint32_t is_admin;
 uint32_t process_integrity;
 uint32_t arch;
 uint32_t windows_version;
 uint32_t timezone_bias;
};
struct packet_t {
 uint32_t length;
 uint64_t rand;
 uint64_t checksum;
 uint32_t old_affid;
 uint32_t command;
 uint32_t subcommand;
 system_info_t si;
 BYTE pad[36];
 data_t bot_id;
 data_t arg;
 data_t data_checksum;
 sig_t sig;
};
```

* **核心网络命令与模块配置指令集**：
  * 网络通信主指令包括：`1024/0`（初始信标回显）、`2048/0..9`（拉取在线记录、更新 C2 列表、获取/下载指令与下载记录、上报截图等主机信息、请求回连/告警 C2）、`4048/0..3`（请求 32 位 PE、DLL/EXE 格式主载荷更新及 Tor 模块）。
  * 本地配置与控制指令覆盖：`0/6`（录屏与截图参数）、`1`（键盘记录目标进程列表）、`2/3/4/5`（目标站点、Web Injects、重定向与屏蔽网站列表）、`7`（触发回连告警）、`8`（自卸载）、`9`（管理员提权重启）、`10`（目标文件收集清单）、`11`（切换 Tor 通信）、`12`（窃密器配置）、`13`（信标超时）、`14`（添加持久化）、`15`（添加防火墙放行）、`16`（进程终止前保存配置）、`17/18`（将主模块连同保护模块注入如任务管理器等进程并隐藏）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Europol: Operation Endgame Strikes Again (May 2025)](https://www.europol.europa.eu/media-press/newsroom/news/operation-endgame-strikes-again-ransomware-kill-chain-broken-its-source)
  * [Zscaler: Operation Endgame 2.0 - DanaBusted](https://www.zscaler.com/jp/blogs/security-research/operation-endgame-2-0-danabusted)
