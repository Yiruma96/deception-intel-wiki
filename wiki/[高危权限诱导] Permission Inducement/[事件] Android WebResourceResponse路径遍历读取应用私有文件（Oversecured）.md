# [事件] Android WebResourceResponse路径遍历读取应用私有文件（Oversecured）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 WebResourceResponse 路径遍历读取应用私有文件  
> **漏洞/事件标识**：`Oversecured — Vulnerabilities in WebResourceResponse` ｜ **公开日期**：2021-05-03 ｜ **采集批次**：`Hop 230A`（`v9.2.0`）

## 1. 核心机制与权限边界绕过分析
Oversecured 披露 Android WebView 自定义请求拦截（`WebResourceResponse`）中的路径遍历风险：当应用直接基于解码后的路径片段拼接本地缓存目录并返回文件内容时，嵌入网页可跨出预定资源目录读取应用私有配置与认证凭据。

## 2. 界面诱骗与交互利用面（§0）
在正常应用内置网页加载过程中静默触发本地文件越权读取，全程不触发任何系统存储权限弹窗。

## 3. 端侧行为序列
1. 恶意网页或脚本在存在路径校验缺陷的宿主 WebView 中加载运行。
2. 网页发起构造的本地资源请求，借未规范化的路径拼接越界指向应用私有目录。
3. 宿主拦截回调将敏感私有文件内容返回网页上下文，造成凭据泄露。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 伪装普通内置活动页或帮助文档加载，用户完全无感后台私有认证数据被静默读取。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 使用官方 `WebViewAssetLoader` 替代手工路径拼接，并对所有映射本地文件路径执行规范化前缀边界校验。 |
| **HSDR（端侧检测响应）** | 监测 WebView 渲染进程上下文异常触发应用私有偏好或数据库文件读取与外传的行为。 |
| **page-tagger（界面识别）** | 对诱导在目标应用内置浏览器中打开未知外部链接的钓鱼消息与跳转页进行拦截。 |
| **3B Agent（端侧智能体）** | 阻断 WebView 资源拦截层向非预定义静态资源目录以外的应用私有路径返回文件流。 |

## 6. 一手来源与溯源证据
- [Oversecured (2021-05-03) — Android: Exploring Vulnerabilities in WebResourceResponse](https://oversecured.com/blog/android-exploring-vulnerabilities-in-webresourceresponse)
