# [事件] macOS Intego X9杀软特权守护进程PID复用绕过XPC鉴权（Quarkslab）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M4 Intego X9 杀软特权守护进程 PID 复用绕过 XPC 签名鉴权（Quarkslab）  
> **漏洞/事件标识**：`Quarkslab — Intego X9 Part 2 (virusbarriers PID Reuse)` ｜ **公开日期**：2026-02-26 ｜ **采集批次**：`Hop 234B`（`v9.4.0`）

## 1. 核心机制与权限边界绕过分析
Quarkslab 深入逆向 macOS 知名安全软件 **Intego X9** 的 Root 守护进程 `virusbarriers` 及其客户端验证函数 `NTGCodeSigningVerifier::verifyXPCConnection:error:`：当审计令牌获取异常时代码回退至基于进程号（PID）校验 XPC 连接方代码签名，使本地低权限恶意进程可借 PID 复用竞态伪装受信任客户端，免密调用 Root 特权方法实现提权。

## 2. 界面诱骗与交互利用面（§0）
用户此前为安装杀毒软件已主动输入管理员密码并授予完全磁盘访问等最高权限，后续本地提权全程免密码弹窗借壳完成。

## 3. 端侧行为序列
1. 目标 macOS 终端已安装并运行带持久化 Root 守护进程的 Intego X9 安全套件。
2. 本地低权限恶意载荷连接 `virusbarriers` Mach 服务，利用 PID 复用竞态绕过客户端签名验证。
3. 在零管理员密码确认框状态下调用 Root 守护进程暴露的高危接口完成权限提升。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 寄生于用户高度信任的安全防护软件常驻特权服务，完全隐蔽跳过系统管理员认证提示。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 所有 macOS 特权 XPC 服务端必须严格绑定不可复用的审计令牌（Audit Token）进行代码签名核验，严禁回退至基于 PID 的校验逻辑。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 中监控非常规非厂商进程尝试连接安全软件特权 Mach 服务并伴随高频进程替换行为。 |
| **page-tagger（界面识别）** | 对诱导关闭系统保护或下载旧版未修复安全软件的钓鱼站点实施拦截。 |
| **3B Agent（端侧智能体）** | 检测到低信誉进程向第三方安全套件特权守护进程发起异常 XPC 调用时立即阻断。 |

## 6. 一手来源与溯源证据
- [Quarkslab (2026-02-26) — Intego X9: Why Your macOS Antivirus Should Not Trust PIDs](https://blog.quarkslab.com/intego_lpe_macos_2.html)
