package org.example

fun main() {
    val l = staticStackOf<Int>()
    l.push(20)
    l.push(15)
    l.push(10)
    l.push(5)
    val r = staticStackOf<Int>()
    r.push(-5)
    r.push(-7)
    r.push(-9)
    r.push(-2)
    println(l)
    l.pop()
    println(l)
    println()
    println(l.topIndex)
    println(l.top)
    println(l.size)
    println(l.peek())
}

@Suppress("UNCHECKED_CAST")
abstract class StackUsingArray<T> {
    protected open var data: Array<T?> = arrayOfNulls<Any?>(100) as Array<T?>
    private var _topIndex = -1

    val topIndex get() = _topIndex
    val top get() = data[_topIndex]
    val size get() = _topIndex + 1

    fun push(value: T) {
        if (_topIndex == data.size - 1) error("Overflow Exception")
        data[++_topIndex] = value
    }

    fun pop(): T? {
        if (this.isEmpty()) error("Underflow Exception")
        val value = data[_topIndex]
        data[_topIndex--] = null
        return value
    }

    fun peek(): T? = if (this.isNotEmpty()) data[_topIndex] else error("Underflow Exception")

    fun isEmpty() = _topIndex == -1
    fun isNotEmpty() = _topIndex != -1

    /** @return items in the stack in the default order*/
    override fun toString() = data.slice(0.._topIndex).joinToString(prefix = "[", postfix = "]")
}

inline fun <reified T> staticStackOf(size: Int = 100) = object : StackUsingArray<T>() {
    override var data = arrayOfNulls<T>(size)
}

