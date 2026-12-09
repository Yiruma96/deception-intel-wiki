# [事件] OSX DarthMiner伪装热门设计软件破解补丁诱导提权安装流氓根证书与挖矿模块案

* **攻击类型**：macOS 盗版软件破解器伪装诱骗 + 开源 `EmPyre` 后门与 `XMRig` 挖矿投放（脚本内预留已注释的 `osascript` 提权安装流氓根证书劫持逻辑，`OSX.DarthMiner`）
* **活跃时间与地区**：2018 年 12 月由 Malwarebytes Labs 首次披露，2019 年 2 月由 Jamf 年度恶意软件综述进一步剖析 · 全球 · 原文未披露具体感染规模与涉案金额
* **涉事软件与样本**：
  * **伪装恶意应用包**：`Adobe Zii.app.zip`（SHA-256: `ebecdeac53069c9db1207b2e0d1110a73bc289e31b0d3261d903163ca4b1e31e`），冒充 Adobe 破解工具 `Adobe Zii`，采用通用 Automator 图标；内附诱饵包 `sample.zip` / `__MACOSX/sample.app`
  * **载荷脚本与持久化项**：远程 Python 阶段脚本 `https://ptpb.pw/jj9a`、二阶段脚本 `/private/tmp/uploadminer.sh`（Jamf 亦记作 `/tmp/uploadminer.sh`）、持久化启动代理 `~/Library/LaunchAgents/com.proxy.initialize.plist`（EmPyre 后门）与 `~/Library/LaunchAgents/com.apple.rig.plist`（XMRig 矿工）、矿工及配置 `/Users/Shared/xmrig` 与 `/Users/Shared/config.json`
  * **C2 与相关基础设施**：`46.226.108.171`（80 端口承载 `sample.zip`、plist 与矿工下载；4444 端口运行 EmPyre 服务端 `/news.php`；已注释代理脚本指向 `46.226.108.171:8080` 与 `http://mitm.it/cert/pem` / `verysecurecert.pem`）
  * **恶意家族**：`OSX.DarthMiner`（组合开源 `EmPyre` 后门与 `XMRig` 门罗币矿工）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：知名设计软件破解工具伪装传播

* **行为序列与强迫交互**：
  1. 攻击者面向寻求免费激活 Adobe 创意软件的 macOS 用户，在非官方渠道散布名为 `Adobe Zii.app.zip` 的恶意安装包。
  2. 尽管该软件冒用知名 Adobe 破解工具 `Adobe Zii` 的名称，但其并未使用正版破解器常见的 Adobe Creative Cloud 图标，而是呈通用 macOS Automator 小程序外观。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Automator 启动双路执行与“真破解器”障眼法

* **行为序列与强迫交互**：
  1. 用户双击放行该伪装程序后，其内置 Automator Shell 动作立即向后台拉取并管道运行远端混淆 Python 脚本（`ptpb.pw/jj9a`）。
  2. 同时从 `46.226.108.171:80` 下载 `sample.zip` 并解压启动 `__MACOSX/sample.app`——一个真实版本的 `Adobe Zii` 应用程序界面，借此制造破解工具正常生效的假象以稳住受害者。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：出站防火墙检测、EmPyre 上线与预留提权根证书逻辑

* **行为序列与强迫交互**：
  1. 后台解混淆执行的 Python 脚本先检测系统是否运行出站防火墙 `Little Snitch`（若检测到则主动退出，尽管初始下载流量此时早已触发过防火墙告警）。
  2. 未发现 `Little Snitch` 后，脚本伪造 Windows IE `User-Agent` 与特定 `Cookie` 请求 `46.226.108.171:4444/news.php` 的 `EmPyre` 远控后端，对返回载荷做 RC4 解密并执行。
  3. EmPyre 通道下发二阶段脚本 `/private/tmp/uploadminer.sh`；该脚本首行包含一段**已被 `#` 注释未激活**的 `osascript ... with administrator privileges` 指令，设计意图为索取管理员授权将 Wi-Fi HTTP/HTTPS 代理指向 `46.226.108.171:8080`，下载 `mitmproxy` 根证书并写入 `/Library/Keychains/System.keychain` 信任库以劫持加密流量（捕获样本中该行尚未启用，仅作潜在能力留存）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：双 LaunchAgent 持久化与 XMRig 挖矿驻留收割

* **行为序列与强迫交互**：
  1. `uploadminer.sh` 在 `~/Library/LaunchAgents/` 下写入并加载两个开机自启代理：`com.proxy.initialize.plist`（持久化维持 EmPyre 后门脚本上线）与 `com.apple.rig.plist`（冒用 `com.apple.` 前缀持续守护挖矿进程）。
  2. 同时将开源门罗币矿工 `xmrig` 与配置文件 `config.json` 落盘至 `/Users/Shared/` 并后台拉起，长期盗用主机 CPU/GPU 算力挖矿；由于设备同时驻留完整 EmPyre 远控后门，受害系统还面临任意命令下发与数据窃取的二次风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Automator 外壳与诱饵并置机制**：样本主体并非原生编译的 Mach-O 二进制，而是将指令直接封装在 macOS Automator 工作流中（可通过 Automator 打开查看），并发执行静默远控拉取与真实 `Adobe Zii`（`sample.app`）障眼法启动，显著降低用户早期怀疑。
* **EmPyre 远控 Stager 通信特征**：一阶段 Python 脚本在本地检查 `Little Snitch` 进程后，携带固定浏览器标识头与会话 Cookie 向 `46.226.108.171:4444/news.php` 请求后续指令，读取响应前 4 字节作为 IV 并与内置密钥尾部拼接执行 RC4 流解密，随后在内存中直接加载运行。
* **预留中间人劫持与证书信任库修改接口**：二阶段 `uploadminer.sh` 中留有被注释的 `osascript` 提权语句（结合 `with administrator privileges` 调用 `networksetup` 篡改 `Wi-Fi` 代理，并经 `security add-trusted-cert -d -r trustRoot` 将 `mitmproxy` 根 CA 注入 `System.keychain`）。该模式虽在本次在野样本中被注释关闭，但一旦启用即可诱骗用户输入管理员密码实现全量 HTTPS 明文监听。
* **启动代理命名暴露与防御要点**：矿工代理 `com.apple.rig.plist` 因可疑地冒用 `com.apple.` 前缀而成为安全研究员定位该家族的直接线索。端侧防御应杜绝运行盗版破解工具，重点监测非签名 Automator 小程序调用 `curl` 管道执行远端脚本、`~/Library/LaunchAgents/` 新增伪造 `com.apple.` 启动项、`/Users/Shared/` 释放可疑挖矿可执行文件及提权修改网络代理与系统根证书信任库的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mac malware combines EmPyre backdoor and XMRig miner - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2018/12/mac-malware-combines-empyre-backdoor-and-xmrig-miner)
  * [The Mac Malware of 2018: A Comprehensive Analysis - Jamf](https://www.jamf.com/blog/the-mac-malware-of-2018)
