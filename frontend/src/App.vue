<template>
  <div class="common-layout">
    <el-container>
      <el-header>
        <el-menu
          router="true"
          :default-active="$route.path"
          class="el-menu-demo"
          mode="horizontal"
          :ellipsis="false"
        >
          <el-menu-item index="/">
            <img
              style="width: 100px"
              src="https://element-plus.org/images/element-plus-logo.svg"
              alt="Element logo"
            />
          </el-menu-item>

          <el-menu-item index="/">首页</el-menu-item>
          <el-menu-item index="/timeline">时间线</el-menu-item>
          <el-menu-item index="/category">分类</el-menu-item>
          <el-menu-item index="/message">留言板</el-menu-item>
          <el-menu-item index="/login">登录</el-menu-item>
        </el-menu>
      </el-header>

      <el-main>
        <RouterView />
      </el-main>

      <el-footer><p>© 2026 - 2026 OurBlog</p></el-footer>
    </el-container>
  </div>
</template>

<script lang="ts" setup></script>

<style scoped>
.el-menu--horizontal > .el-menu-item:nth-child(1) {
  margin-right: auto;
}

.el-menu-item img {
  vertical-align: middle;
}

/* .el-main {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
} */

.el-footer {
  text-align: center;
  position: fixed;
  right: 0;
  bottom: 0;
  left: 0;
}

/* a {
  text-decoration: none;
} */
</style>
