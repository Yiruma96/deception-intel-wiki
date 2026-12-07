# [事件] Android隐式Intent权限标志透传致任意内容提供者越权（Oversecured）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 隐式 Intent 权限标志透传致任意内容提供者越权  
> **漏洞/事件标识**：`Oversecured — Gaining Access to Arbitrary Content Providers` ｜ **公开日期**：2021-01-15 ｜ **采集批次**：`Hop 230A`（`v9.2.0`）

## 1. 核心机制与权限边界绕过分析
Oversecured 剖析 Android 隐式 Intent 拦截与 URI 临时读写授权标志透传缺陷：当高权限应用携带外部传入 URI 及临时授权标志发出隐式 Intent 时，低权限恶意应用可注册匹配过滤器截获该 Intent，从而借壳获取宿主本有的内容提供者（如通讯录或私有文件）访问权。

## 2. 界面诱骗与交互利用面（§0）
借由系统选择器或默认隐式跳转流程无感转移高权限应用的数据访问能力，用户不会收到针对恶意应用的新增权限弹窗。

## 3. 端侧行为序列
1. 恶意应用在清单中注册宽泛的隐式 Intent 过滤器以监听目标宿主的对外跳转。
2. 诱导或触发高权限宿主构造携带敏感 URI 与临时授权标志的隐式 Intent。
3. 恶意应用截获该 Intent 并凭继承的临时 URI 权限读取宿主可访问的私有或系统内容提供者。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 伪装文档阅读器、图片查看器或系统分享接收端，诱导用户在“打开方式”中设为默认或点击接收。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 对外发送携带 URI 的隐式 Intent 前必须剥离不安全的临时授权标志，并尽可能改为显式目标组件调用。 |
| **HSDR（端侧检测响应）** | 监测零敏感权限应用通过接收隐式 Intent 异常获取高危系统内容提供者读取句柄的行为。 |
| **page-tagger（界面识别）** | 识别诱导用户将未知工具设为系统默认文件/链接打开器的异常引导界面。 |
| **3B Agent（端侧智能体）** | 阻断高权限应用向非可信第三方隐式透传受保护私有文件或系统通讯录 URI 授权标志。 |

## 6. 一手来源与溯源证据
- [Oversecured (2021-01-15) — Gaining Access to Arbitrary Content Providers](https://oversecured.com/blog/gaining-access-to-arbitrary-content-providers)
