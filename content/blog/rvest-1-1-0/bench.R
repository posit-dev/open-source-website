bench_one <- function(lib) {
  callr::r(
    function() {
      library(rvest)
      rows <- paste0(
        "<tr>", strrep("<td>cell <b>x</b></td>", 5), "</tr>",
        collapse = ""
      )
      html <- paste0(
        "<html><body><table><tr>",
        strrep("<th>h</th>", 5), "</tr>",
        paste(rep(rows, 200), collapse = ""),
        "</table></body></html>"
      )
      app <- webfakes::new_app()
      app$get("/", function(req, res) res$set_type("text/html")$send(html))
      srv <- webfakes::new_app_process(app)
      url <- srv$url()

      # warm up browser
      invisible(read_html_live(url))

      t <- function(expr) unname(system.time(expr)["elapsed"])
      live <- read_html_live(url)
      c(
        open_5_pages = t(for (i in 1:5) read_html_live(url)),
        text_1000_cells = t(html_text2(html_elements(live, "td"))),
        html_table = t(html_table(live)),
        end_to_end = t({
          for (i in 1:3) {
            p <- read_html_live(url)
            html_table(p)
            html_text2(html_elements(p, "td"))
          }
        })
      )
    },
    libpath = lib
  )
}

deps <- c("chromote", "webfakes", "callr")
lib_old <- file.path(tempdir(), "lib-old")
lib_new <- file.path(tempdir(), "lib-new")
dir.create(lib_old)
dir.create(lib_new)
pak::pkg_install(c("rvest@1.0.5", deps), lib = lib_old, ask = FALSE)
pak::pkg_install(c("rvest@1.1.0", deps), lib = lib_new, ask = FALSE)

old <- bench_one(lib_old)
new <- bench_one(lib_new)
res <- data.frame(
  task = names(old),
  rvest_1.0.5 = round(old, 2),
  rvest_1.1.0 = round(new, 2),
  speedup = round(old / new, 1),
  row.names = NULL
)
print(res)
