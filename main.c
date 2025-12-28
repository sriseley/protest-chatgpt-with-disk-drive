#include <stdio.h>
#include <fcntl.h>
#include <sys/ioctl.h>
#include <linux/cdrom.h>



int main(void) {
    printf("Hello world\n");

    int fd;

    fd = open("/dev/cdrom", O_RDWR | O_NONBLOCK);

    printf("Opened device\n");

    ioctl(fd, CDROMEJECT);

    return 0;
}
