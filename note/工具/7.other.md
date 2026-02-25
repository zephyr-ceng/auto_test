# Jmeter

## 简介

**Apache的java开源项目，可以做接口测试和性能测试可跨平台，高拓展性，采用多线程**

## 环境搭建

**java 环境配置，windows直接运行`jmeter.bat`语言修改 如下**

<img src="assets/jmter.png"/>

### 元件

<img src="assets/image-20220412153952667.png" alt="image-20220412153952667" style="zoom:150%;" />

### 同一作用域

![image-20220412154552635](assets/image-20220412154552635.png)

例：某支付系统，需要用1000个不同的用户登录，并使用添加不同的测试金额数据访问支付接口？

![image-20220412171653760](assets/image-20220412171653760-16497550171811.png)



## jenkins  CI/CD 

### 持续集成 / 持续交付

```ini
持续集成: 开发人员能够频繁将其代码集成到公共代码仓库的主分支中
持续交付: 通常能够将构建部署的每个步骤自动化
持续部署: 一种更高程度的自动化，无论何时对代码进行重大更改，都会自动进行构建/部署。
```

### 流程：

- 开发人员提交代码到Git/Svn上
- 通过Jenkins进行触发响应的操作，例如拉取代码、编译代码、代码打包等
- 进行自动构建环境以及发布，即自动部署
- 环境部署完毕后进行自动化测试
- 发送通知或者邮件告知相关人员本次发布以及测试结果

![img](assets/watermark,type_ZmFuZ3poZW5naGVpdGk,shadow_10,text_aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L2hsa3Q1MjE=,size_16,color_FFFFFF,t_70.png)