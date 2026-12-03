package org.example

fun main() {
    val queue = queueOf<Int>(1)
    queue.enqueue(10)
    queue.enqueue(5)
    println(queue)
    queue.dequeue()
    println(queue)
    queue.enqueue(4)
    println(queue)
}

@Suppress("Unchecked_Cast")
abstract class QueueUsingArray<T> {
    protected open var data: Array<T?> = arrayOfNulls<Any?>(10) as Array<T?>
    private var frontIndex = 0
    private var _size = 0

    val size get() = _size
    val isEmpty get() = _size == 0
    val isNotEmpty get() = _size != 0
    val first: T?
        get() {
            if (isEmpty) error("Queue is empty.")
            return data[frontIndex]
        }

    private fun resize(newSize: Int) {
        val oldData = data
        val newData = arrayOfNulls<Any?>(newSize) as Array<T?>
        var oldIndex = frontIndex
        for (i in 0 until _size) {
            newData[i] = oldData[oldIndex]
            oldIndex = (oldIndex + 1) % oldData.size
        }
        data = newData
        frontIndex = 0
    }

    fun enqueue(value: T) {
        if (_size == data.size) resize(maxOf(1, data.size * 2))
        val index = (frontIndex + _size) % data.size
        data[index] = value
        _size++
    }

    fun dequeue(): T? {
        if (isEmpty) error("Queue underflow.")
        val value = data[frontIndex]
        data[frontIndex] = null
        frontIndex = (frontIndex + 1) % data.size
        _size--

        val newCapacity = maxOf(1, data.size / 2)
        if (data.size > 16 && _size <= data.size / 4 && newCapacity != data.size)
            resize(newCapacity)

        return value
    }

    override fun toString() = buildString {
        append('[')
        for (i in 0 until size) {
            val index = (frontIndex + i) % data.size
            append(data[index])
            if (i < size - 1) append(", ")
        }
        append(']')
    }
}

inline fun <reified T> queueOf(size: Int) = object : QueueUsingArray<T>() {
    override var data: Array<T?> = arrayOfNulls<T?>(size)
}
