# [事件] Akira勒索团伙无MFA虚拟专网入侵与自带脆弱驱动对抗

* **攻击类型**：企业级勒索软件入侵与双重勒索（无 MFA VPN 边界突破 / 已知漏洞利用 / 自带脆弱驱动 BYOVD 终止安全软件 / 混合加密与数据窃密）
* **活跃时间与地区**：2023 年 3 月起持续活跃（CISA/FBI 等多国机构于 2024 年 4 月 18 日首次联合发布预警，2025 年 11 月 13 日更新至 2025 年 11 月最新 TTP 与 IOC）· 波及北美、欧洲及澳大利亚的众多企业与关键基础设施实体（涵盖教育机构、关键制造、信息技术、医疗卫生、金融服务及食品农业等领域；以中小企业为主，亦波及大型机构）· 截至 2025 年 9 月底，Akira 勒索团伙累计声称索取勒索收益约 **2.4417 亿美元**；部分事件中从初始入侵到完成数据外泄仅耗时**略超 2 小时**。
* **涉事软件与样本**：
  * **关联威胁行为体**：Akira（关联集群 Storm-1567、Howling Scorpius、Punk Spider、Gold Sahara，并与已解散的 Conti 勒索团伙存在潜在关联）
  * **勒索加密器家族与变种**：`Akira`（早期 C++ 编写，加密后缀 `.akira`）、`Megazord`（2023 年 8 月起出现、Rust 编写的 Windows 加密器，加密后缀 `.powerranges`，2024 年后基本停用）、`Akira_v2`（Rust 升级版，面向 Windows 与 Linux ESXi / Nutanix AHV，加密后缀 `.akira`、`.powerranges`、`.akiranew` 或 `.aki`，需校验 `Build ID` 才可执行）
  * **勒索信文件名**：`fn.txt`、`akira_readme.txt`（位于 `C:` 根目录与 `C:\Users` 各用户主目录）；ESXi 变种为 `akiranew.txt`
  * **核心利用漏洞**：Cisco AnyConnect `CVE-2020-3259`（CWE-200）、`CVE-2023-20269`（CWE-288）；SonicWall `CVE-2024-40766`（CWE-284）；Veeam Backup & Replication `CVE-2023-27532`、`CVE-2024-40711`
  * **自带脆弱驱动与安全对抗工具**：`POORTRY`（带有效签名的恶意脆弱 Windows 驱动，用于 BYOVD）、`STONESTOP`（`POORTRY` 加载器/安装器）、`PowerTool`（利用 Zemana AntiMalware 驱动终止杀软进程）、`PCHunter64`、`HeartCrypt`（加壳混淆服务）、`SystemBC`（RAT 与代理木马）
  * **滥用的合法/开源工具**：`AdFind`、`Advanced IP Scanner`、`SoftPerfect (netscan.exe)`、`NetScan`、`DiskCheck`、`SharpDomainSpray`、`Mimikatz`、`LaZagne`、`NetExec`、`Impacket (wmiexec.py)`、`Cobalt Strike`、`AnyDesk`、`LogMeIn`、`MobaXterm`、`RustDesk`、`Level.io`（含伪装木马化版本 `level.exe`、`level-windows-amd64.exe`）、`OpenSSH`、`Ngrok`、`CLOUDFLARED`、`PSEXESVC.exe`、`7-zip`、`WinRAR`、`FileZilla`、`WinSCP`、`PuTTY/PSCP`、`RClone`、`Mega`、`Vssadmin.exe`
  * **代表性样本哈希（CISA AA24-109A 披露）**：
    * `w.exe`（SHA-256）：`d2fd0654710c27dcf37b6c1437880020824e161dd0bf28e3a133ed777242a0ca`、`bfd5fc6cd3dea74738ac7025fa14ea844f400708df2293572796568f65bd6b61`、`c0f706ff43936c1bb19db4f39b11129c3fc8ddafbd159852475ef99a246b2f79`
    * `Win.exe` / `akira.exe`（SHA-256）：`dcfa2800754e5722acf94987bb03e814edcb9acebda37df6da1987bf48e5b05e`、`7266e2afb5c70788c018d684698b0940eded4cb863f2b33f4edd31b59d1eab1d`
    * `Akira_v2`（SHA-256）：`3298d203c2acb68c474e5fdad8379181890b4403d6491c523c13730129be3f75`、`0ee1d284ed663073872012c7bde7fac5ca1121403f1a5d2d5411317df282796c`
    * `Megazord`（SHA-256）：`ffd9f58e5fe8502249c67cad0123ceeeaa6e9f69b4ec9f9e21511809849eb8fc`、`dfe6fddc67bdc93b9947430b966da2877fda094edf3e21e6f0ba98a84bc53198`、`131da83b521f610819141d5c740313ce46578374abb22ef504a7593955a65f07` 等 10 个样本
    * `Ladon.exe`（SHA-256）：`58359209e215a9fc0dafd14039121398559790dba9aa2398c457348ee1cb8a4d`
    * `qKtul.vbs`（SHA-256）：`f3465d7e49b609defa1e2b6cfcc86ffa30c72246cb2744dbf50736c5f3d74d5`
    * `s64.dll`（后门，SHA-256）：`58afef43cec0ee7a2fbfd9cdd5b71f55f971672d5e523a400b82b98c752ca5b7`
    * `win_locker.exe`（SHA-256）：`CFA209D56E296C40B32815270060E539963D68CDA3285C5F393C97EB3C960D37`
    * `VeeamHax.exe`（SHA-256）：`aaa6041912a6ba3cf167ecdb90a434a62feaf08639c59705847706b9f492015d`
    * `Veeam-Get-Creds.ps1`（SHA-256）：`18051333e658c4816ff3576a2e9d97fe2a1196ac0ea5ed9ba386c46defafdb88`
    * `PowershellKerberos TicketDumper`（SHA-256）：`5e1e3bf6999126ae4aa52146280fdb913912632e8bac4f54e98c58821a307d32`
    * Linux/Unix ELF 样本（SHA-256）：`e1321a4b2b104f31aceaf4b19c5559e40ba35b73a754d3ae13d8e90c53146c0f`、`74f497088b49b745e6377b32ed5d9dfaef3c84c7c0bb50fabf30363ad2e0bfb1`、`3d2b58ef6df743ce58669d7387ff94740ceb0122c4fc1c4ffd81af00e72e60a4`
    * `123.zip`（MD5，内含加密恶意软件与 AnyDesk 安装包）：`57D1AEB41D9CFEA4D6899724BC4B09A5`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无 MFA 边界突破与初始访问

* **行为序列与强迫交互**：
  1. 攻击者优先扫描并锁定未启用多因素认证（MFA）的企业 VPN 服务（包括 Cisco AnyConnect、SonicWall 等边界设备）。
  2. 通过以下入口获取初始访问权限：利用已知漏洞（如 Cisco `CVE-2020-3259`、`CVE-2023-20269`，SonicWall `CVE-2024-40766`）；通过初始访问代理（IAB）购买凭证、对 VPN/SSH 端点暴力破解，或使用 `SharpDomainSpray` 实施密码喷洒；利用暴露在公网的 RDP 服务；以及发送含恶意附件或恶意链接的鱼叉式钓鱼邮件，或利用 VB 脚本（`.vbs`）宏/脚本执行命令。
  3. 在部分案件中，攻击者利用路由器 IP 通过 SSH 隧道潜入内网，随后针对未打补丁的 Veeam Backup and Replication 备份服务器漏洞（`CVE-2023-27532`、`CVE-2024-40711`）提权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段鱼叉钓鱼邮件或诱骗对话的具体文案。

#### 阶段 2：内网侦察、凭证窃取与高权限接管

* **行为序列与强迫交互**：
  1. 取得初始落脚点后，攻击者创建新的域管理员或本地管理员账户（如在域控创建名为 `itadm` 的管理账户）以维持持久化，并滥用 `AnyDesk`、`LogMeIn`、`Level.io`（含木马化 `level.exe`）混入正常运维流量。
  2. 使用 `SoftPerfect (netscan.exe)`、`Advanced IP Scanner`、`NetScan`、`AdFind`、`nltest` 及 `net` 等工具快速枚举域控制器、域信任关系与共享目录。
  3. 通过 Kerberoasting、`Mimikatz`、`LaZagne`、`rundll32.exe comsvcs.dll MiniDump` 转储 LSASS 内存凭据，或使用 `NetExec --dpapi`、Chrome/Firefox 数据库复制提取浏览器及 Windows 凭据管理器密码，并借助 `VeeamHax.exe`、`Veeam-Get-Creds.ps1` 提取备份服务器明文凭据。
  4. 在部分针对虚拟化环境的事件中，攻击者甚至直接关闭域控虚拟机电源、复制其 `VMDK` 磁盘文件并挂载至新建虚拟机，从而离线提取 `NTDS.dit` 与 `SYSTEM` 注册表配置单元以接管最高域管理员权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：BYOVD 脆弱驱动加载与端侧防线解除

* **行为序列与强迫交互**：
  1. 在大规模横向移动和加密前，攻击者通过 `STONESTOP` 加载器向端侧投放并加载带有效数字签名的脆弱 Windows 驱动 `POORTRY`，实施自带脆弱驱动（BYOVD）攻击。
  2. 同时借助 `PowerTool` 利用 Zemana AntiMalware 驱动漏洞，强行终止端侧防病毒软件与 EDR 防护进程，或直接卸载 EDR 代理；使用 `takeown`/`icacls` 修改目录和文件访问控制权限，并通过 `allssh modify_firewall` 在 `eth0` 接口开放特定端口。
  3. 使用 `Ngrok`、`Cloudflare Tunnel`、`SystemBC` 建立加密反向代理与隐蔽 C2 通道，通过 `Cobalt Strike`、`Impacket (wmiexec.py)`、`PSEXESVC.exe`、`RDP`、`SSH`、`MobaXterm` 向全网服务器及虚拟机宿主（VMware ESXi、Hyper-V、Nutanix AHV）横向扩展。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：快速数据外泄、卷影删除与双重勒索施压

* **行为序列与强迫交互**：
  1. 攻击者使用 `snaffler.exe` 枚举敏感数据，调用 `WinRAR` 或 `7-zip` 压缩打包，并通过 `WinSCP`、`FileZilla`、`PuTTY/PSCP` 或 `RClone` 经 FTP/SFTP/Ngrok 隧道将敏感数据外传至 `Mega` 等云存储或自控服务器（部分事件自初始入侵起仅略超 2 小时即完成外泄）。
  2. 通过 PowerShell（`Get-WmiObject Win32_Shadowcopy | Remove-WmiObject`）与 `Vssadmin.exe` 清除 Windows 卷影副本（VSS），阻断本地恢复；随后启动 `w.exe` / `Akira_v2` 混合加密全网主机与 ESXi/AHV 虚拟机磁盘文件，并在 `C:` 与 `C:\Users` 下生成 `fn.txt`、`akira_readme.txt`（或 `akiranew.txt`）勒索信。
  3. 勒索信中不直接标明具体赎金金额，而是给受害企业分配唯一代码与 Tor `.onion` 谈判链接；受害方主动联系后，攻击者才给出比特币收款地址与赎金要求，并威胁在 Tor 网络公开外泄数据，甚至直接致电受害企业施加心理压迫。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】（勒索信与谈判施压机制）**
> * 勒索信（`fn.txt` / `akira_readme.txt` / `akiranew.txt`）向每家受害企业提供唯一识别码及通过 Tor 网络访问 `.onion` 联系地址的操作指引；初始勒索信不写明具体赎金数额或付款说明，待受害方上线联系后再行告知比特币钱包地址与赎金金额，并威胁若不付款将在 Tor 网络曝光窃取数据，部分案件中还直接致电受害公司施压。

---

### 真实样本静态逆向与代码对抗特征

* **加密与抗分析参数（`Akira` / `Akira_v2`）**：
  * 采用 **ChaCha20 流加密 + RSA 公钥体制**混合加密方案，依据文件类型与体积动态选择全量或部分加密。
  * `Akira_v2`（Rust 编写）强制要求命令行或运行环境携带特定 **Build ID** 才可执行，否则拒绝运行以阻碍沙箱动态分析；支持 `-p --encryption_path`（指定目标目录）、`-s --share_file`（指定网络共享路径）、`-n --encryption_percent`（加密比例）、`--fork`（派生子进程并发加密）、`vmonly`（仅针对虚拟机）及 `stopvm`（强行关闭运行中虚拟机）等参数。
* **侦察、凭据窃取与破坏恢复关键命令（CISA AA24-109A 披露）**：
  ```powershell
  # 域控与域信任侦察
  nltest /dclist:
  nltest /DOMAIN_TRUSTS
  net group "Domain admins" /dom
  net localgroup "Administrators" /dom
  tasklist

  # 利用 esentutl 复制 Firefox 与 Chrome 凭据数据库
  cmd.exe /Q /c esentutl.exe /y "C:\Users\<username>\AppData\Roaming\Mozilla\Firefox\Profiles\<firefox_profile_id>.defaultrelease\key4.db" /d "C:\Users\<username>\AppData\Roaming\Mozilla\Firefox\Profiles\<firefox_profile_id>.defaultrelease\key4.db.tmp"
  cmd.exe /Q /c esentutl.exe /y "C:\Users\<username>\AppData\Local\Google\Chrome\User Data\Default\Login Data" /d "C:\Users\<username>\AppData\Local\Google\Chrome\User Data\Default\Login Data.tmp"

  # 转储 LSASS 内存与删除卷影副本
  rundll32.exe c:\Windows\System32\comsvcs.dll, MiniDump ((Get-Process lsass).Id) C:\windows\temp\lsass.dmp full
  powershell.exe -Command "Get-WmiObject Win32_Shadowcopy | Remove-WmiObject"
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CISA Advisory AA24-109A: #StopRansomware Akira Ransomware](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-109a)
