module day01
    use aoc, only: aoc_line, get_data, set_debug, printd
    implicit none
contains
    subroutine solve()
        type(aoc_line), allocatable :: lines(:)
        character(:), allocatable :: data
        type :: int_pair
            integer :: item_id
            integer :: count
        end type int_pair
        type(int_pair), allocatable :: items(:)
        integer :: n, i, val, j, items_size

        call get_data(1, lines, data)
        n = size(lines)
        allocate(items(n))

        items(:)%count = 0
        items_size = 0
        do i = 1, n
            ! item id is the integer value of the line
            ! count is how often that item appears in the list
            read(lines(i)%text, *) val
            
            do j = 1, n
                if (val == items(j)%item_id) then
                    items(j)%count = items(j)%count + 1
                    exit
                else if (items(j)%count == 0) then
                    items(j)%item_id = val
                    items(j)%count = 1
                    items_size = items_size + 1
                    exit
                end if
            end do
        end do

        ! sort in place by count
        do i = 1, items_size - 1
            do j = i + 1, items_size
                if (items(i)%count < items(j)%count) then
                    ! swap
                    val = items(i)%item_id
                    items(i)%item_id = items(j)%item_id
                    items(j)%item_id = val

                    val = items(i)%count
                    items(i)%count = items(j)%count
                    items(j)%count = val
                end if
            end do
        end do

        val = items(1)%item_id * items(2)%item_id * items(3)%item_id
        print *, val

        val = items(items_size)%item_id * items(items_size-1)%item_id * items(items_size-2)%item_id
        print *, val

    end subroutine solve
end module day01

program day01_main
    use day01, only: solve
    implicit none
    call solve()
end program day01_main