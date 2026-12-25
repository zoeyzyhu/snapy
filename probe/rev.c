/* rev ADDR: time one reverse lookup in a small native program */
#include <netdb.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/time.h>
int main(int argc, char** argv) {
  struct addrinfo hints, *res;
  struct timeval a, b;
  char host[NI_MAXHOST], port[NI_MAXSERV];
  memset(&hints, 0, sizeof hints);
  hints.ai_family = AF_INET6;
  hints.ai_flags = AI_V4MAPPED | AI_ALL | AI_NUMERICSERV;
  hints.ai_socktype = SOCK_STREAM;
  if (argc < 2 || getaddrinfo(argv[1], "29500", &hints, &res)) return 2;
  gettimeofday(&a, 0);
  int e = getnameinfo(res->ai_addr, res->ai_addrlen, host, sizeof host, port, sizeof port, NI_NUMERICSERV);
  gettimeofday(&b, 0);
  printf("%8.3f s  native getnameinfo(%s) err=%d -> %s\n",
         (b.tv_sec - a.tv_sec) + (b.tv_usec - a.tv_usec) / 1e6, argv[1], e, e ? "-" : host);
  return 0;
}
